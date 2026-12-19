"""Isolated Playwright child. Only the manager supplies paths and executable settings."""

import hashlib
import json
import sys
from pathlib import Path

ORIGIN = "https://rmgr.invalid/"
SNAPSHOT = """() => {
    const a = document.activeElement, box = a.getBoundingClientRect();
    const style = getComputedStyle(a);
    const root = document.scrollingElement || document.documentElement;
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    let text = "";
    while (walker.nextNode() && text.length < 12000) {
        const node = walker.currentNode, el = node.parentElement;
        if (!node.data.trim() || el.closest("select,script,style") || !el.checkVisibility()) continue;
        const range = new Range();
        range.selectNode(node);
        if (range.getClientRects().length) text += node.data.trim() + "\\n";
    }
    return {
        width: innerWidth, height: innerHeight,
        overflow: Math.max(0, root.scrollWidth - innerWidth),
        focus: {
            id: a.id.slice(0, 128), tag: a.localName, text: a.innerText?.slice(0, 120),
            visible: a.matches(':focus-visible'),
            in_view: box.width > 0 && box.height > 0 && box.bottom > 0 && box.top < innerHeight &&
                     box.right > 0 && box.left < innerWidth,
            outline: style.outline, shadow: style.boxShadow.slice(0, 128)
        },
        selections: Array.from(document.querySelectorAll('select')).slice(0, 32)
            .map(s => [s.id.slice(0,128), s.value.slice(0,256)]),
        disclosures: Array.from(document.querySelectorAll('details[open]')).slice(0, 16)
            .map(d => d.innerText.slice(0, 1024)),
        text: text.slice(0, 12000)
    };
}"""


def render(browser, html, plan, output):
    context = browser.new_context(
        viewport={"width": plan["width"], "height": plan["height"]},
        offline=True,
        service_workers="block",
        accept_downloads=False,
        permissions=[],
    )
    context.set_default_timeout(5000)
    page = context.new_page()
    blocked, errors, snapshots = [], [], []
    served = False

    def reject(url):
        if len(blocked) < 64:
            blocked.append(url[:256])

    def route(request):
        nonlocal served
        if not served and request.request.url == ORIGIN and request.request.is_navigation_request():
            served = True
            request.fulfill(
                status=200,
                content_type="text/html; charset=utf-8",
                body=html,
                headers={"Permissions-Policy": "camera=(), microphone=(), geolocation=()"},
            )
        else:
            reject(request.request.url)
            request.abort()

    def socket(ws):
        reject(ws.url)
        ws.close()

    def popup(other):
        reject("popup")
        other.close()

    context.route("**/*", route)
    context.route_web_socket("**/*", socket)
    context.on("page", popup)
    page.on("pageerror", lambda exc: errors.append(str(exc)[:512]) if len(errors) < 16 else None)
    page.goto(ORIGIN, wait_until="load")
    if not served:
        raise ValueError("local page was not served")
    failures = []
    for i, step in enumerate(plan["steps"], 1):
        for key in step["keys"]:
            page.keyboard.press(key)
        page.wait_for_timeout(step.get("wait_ms", 80))
        obs = page.evaluate(SNAPSHOT)
        obs["matches"] = {}
        for selector, expected_values in step.get("expect", {}).items():
            actual = page.evaluate(
                """s => Array.from(document.querySelectorAll(s))
                .filter(el => el.getClientRects().length && el.checkVisibility())
                .slice(0, 17).map(el => el.innerText.trim().slice(0, 257))""",
                selector,
            )
            obs["matches"][selector] = actual
            if actual != expected_values:
                failures.append(f"step {i} unexpected text for {selector}")
        if obs["overflow"]:
            failures.append(f"step {i} horizontal overflow")
        if "focus" in step and step["focus"] != obs["focus"]["id"]:
            failures.append(f"step {i} unexpected focus")
        for expected in step.get("contains", []):
            if expected not in obs["text"]:
                failures.append(f"step {i} missing {expected}")
        if step.get("screenshot"):
            obs["screenshot"] = f"{i}.png"
            page.screenshot(path=output / obs["screenshot"], timeout=5000)
        snapshots.append(obs)
    if blocked:
        failures.append("blocked external requests or popups")
    if errors:
        failures.append("page errors")
    return {
        "status": "fail" if failures else "pass",
        "browser": browser.version,
        "html_sha256": hashlib.sha256(html).hexdigest(),
        "origin": ORIGIN,
        "offline": True,
        "plan": plan,
        "snapshots": snapshots,
        "blocked": blocked,
        "errors": errors,
        "failures": failures,
    }


def main():
    from playwright.sync_api import sync_playwright

    root = Path.cwd()
    html = (root / "page.html").read_bytes()
    plan = json.loads((root / "plan.json").read_text())
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            channel=sys.argv[1],
            headless=True,
            chromium_sandbox=True,
            timeout=15000,
            args=[
                "--disable-background-networking",
                "--host-resolver-rules=MAP * ~NOTFOUND",
                "--force-webrtc-ip-handling-policy=disable_non_proxied_udp",
            ],
        )
        try:
            return render(browser, html, plan, root)
        finally:
            browser.close()


if __name__ == "__main__":
    try:
        from playwright.sync_api import Error as PlaywrightError
    except ImportError:
        report = {
            "status": "error",
            "error": "Install Playwright in ~/.venvs/casaubon-browser or set RMGR_BROWSER_PYTHON.",
        }
    else:
        try:
            report = main()
        except (OSError, ValueError, PlaywrightError) as exc:
            report = {"status": "error", "error": str(exc).splitlines()[0][:500]}
    Path("result.json").write_text(json.dumps(report, ensure_ascii=False), encoding="utf-8")
