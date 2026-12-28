"""Prepare a campaign on how a reader warrants an inference. Print JSON only."""

import argparse
import json
import sys

from . import policy
from .store import PACKAGE, parse


GENESIS = "docs/history/divine-plurals.md"
BABEL = "docs/history/babel.md"
TOPOLOGY = "docs/research/agreement-topology.md"
TOUCH = "docs/history/command-and-touch.md"
WARRANTS = "research_manager/examples/same-warrant.json"
GREEK = [GENESIS, "sources/_texts/first1k", "casaubon/patristics.py"]

OBJECTIVE = """When two readers agree on a text, what warrants the next step in their arguments?
Start with Genesis 1 and 11. Compare Philo, rabbinic arguments, Julian's exposition of Plato,
Cyril and the secondary report of Proclus. Then try to break the same method on the historical
agreement triangles, the reception of Cyril and the registered disputes. Retain local signatures.
State which relations a partial translation preserves and where it is undefined. Separate speaker,
audience, addressee, executor, product, occasion and responsibility. Distinguish the editor's rule
from an inference a historical participant endorses. Silence, denial and inapplicability differ.

Work offline from the pinned checkout. The Genesis notes are paraphrases with locators.
Do not fabricate originals, attribution, transmission, dates, interviews or unrecorded approvals.
A cited URL is not an inspected passage. Preserve the independent Leo exercise. Keep trial claims
and all proposed bridges outside the registered grants, rules, verdicts and generated modules.
Present each finding as an argument a specialist can challenge, with a textual objection and
the evidence that would decide it. State which finding is a computation and which needs judgment.
Locate the nearest existing theorem before enumerating cases. Prefer one explanatory argument
or a discriminating example to further census tables. Use existing studies and small reusable
interfaces. Avoid another paper for a routine instance, duplicate searches and cosmetic churn.
For a follow-up give the new question, the discriminating case and a concrete test. Stop a line
when only a relabeling remains. Independent criticism, including a defensible counterreading that
removes an attractive result, counts as progress."""

PATCH = """For a patch preserve compatibility and use Python 3.10+ stdlib only. Reuse the
existing implementation where possible. Supply a fast, meaningful unittest that fails by assertion
on the original checkout and passes on the candidate. Guard new symbols and files inside the test.
Check the relevant tests, replay and make test. For Agda use --safe --without-K, no postulates
or holes, and type-check All.agda without libraries. Explain the result in the assigned document.
If the result already exists, identify a genuine counterexample or stop with the evidence."""

CHECK = [
    "Give a runnable, bounded comparison in .rmgr-scratch with explicit inputs, expected and "
    "observed results, at least one control and an independent check. Report a minimal witness "
    "or state the exact negative search domain.",
    "Name the source and passage affected, distinguish the local reading from the trial and "
    "explain the strongest rival. A computation alone cannot settle the historical reading.",
]

# Each group shares evidence and an implementation boundary. The question identifies
# the historical decision to vary, so the initial tasks can run in any order.
GROUPS = {
    "greek": (GREEK, "patristics", [
        "In marcellus 2.2.38, a sculptor addresses his own reason as if addressing another. "
        "Can the same interpretation of address handle both the statue and the human? Identify "
        "the quoted voice from the surrounding sections before attributing an argument.",
        "Compare marcellus 1.4.54 with Genesis Rabbah 8.9. Both invoke a singular after the plural. "
        "Are they answering the same objection? Test which conclusions transfer with the verse pair.",
        "Does arians-2 §31 distinguish the Word’s creative activity from an assistant learning "
        "a command? Reconstruct the contrast with the answering angel. Is absence of a reply enough?",
        "Compare arians-2 §31 with arians-3 §29. Is being addressed compatible with ruling out "
        "a subordinate who has to learn what to do? Exhibit the smallest assumption that prevents it.",
        "In marcellus 2.2.37 can the Word be a co-maker while another god is excluded? Distinguish "
        "the addressee, the maker and the counting criterion and check who is quoted.",
        "Does the use of Genesis 1:26 at arians-2 §§58–59 change between the argument put to an "
        "opponent and the reply? Track making, begetting and the time of the predicate.",
        "Can the distinction of occasions at arians-2 §59 be aligned with the two audiences in "
        "Genesis Rabbah 8.9? Identify a failed correspondence as well as one preserved distinction.",
        "In arians-3 §61, what difference does the contrast between willing to make and begetting "
        "by nature make to a rule transferring the plural to the origin of the Word?",
        "Compare the referent of image in marcellus 2.3.29 and Cyril I.32. Identify a comparison "
        "that fails when the body, human being and model are conflated.",
        "Which hits for ποιήσωμεν are evidence for Genesis 1:26? Compare phrase search, section "
        "identity and quotation scope. Use oration-31 §32 and the sculptor as controls.",
        "Does the unit of comparison change the number of independent arguments in marcellus "
        "1.4.54? Compare the repeated words, their frames and the singular report.",
        "Can Genesis Rabbah 8.3 and the sculpture analogy in marcellus 2.2.38 share a model of "
        "self-address without equating heart and Logos? Give a partial map and its first obstruction.",
    ]),
    "plural": ([GENESIS, BABEL], "plurals", [
        "Can each attribution of work be indexed by actor, occasion, part and whole without identifying Philo’s powers with other traditions’ agents?",
        "Which of Cyril’s objections to external makers in I.32–33 survives at Babel in IV.15 if equal honour is withheld?",
        "Can Philo assign execution of punishment to another while retaining the benefit of correction? Test the move from Confusion 171 to 180–182.",
        "When Rav Huna’s angels deliberate after the making is complete, which orderings of consultation, assent and action remain possible?",
        "Does consultation with one’s own heart in Genesis Rabbah 8.3 falsify a requirement for distinct advisers? Test the effect of allowing a reflexive relation.",
        "When is the second audience in Genesis Rabbah 8.9 answered? Compare an account of Adam with one indexed to subsequent generation.",
        "How does the moral example for rulers in Genesis Rabbah 8.8 fare if explanation must predict a productive role for the addressee?",
        "Can a conversation have one successful rebuttal yet two incompatible positive explanations? Compare Samlai with Sanhedrin 38b on the same objection.",
        "Which smallest subset of verse order, proximity and verb identity separates the actual verse choices in Sanhedrin 38b from the available alternatives?",
        "What changes when a speech addressed by the Trinity to itself is treated as several speakers addressing external helpers? Isolate the assumption using Cyril’s image argument.",
        "Does Julian’s argument for differences of character survive if his concession about the division of language is treated as a temporary premise?",
        "How much of the apparent agreement at Babel disappears when Julian’s argument and Cyril’s report of it share one evidential source?",
        "Which joint predictions about Genesis 1 and 11 fail on a single reader when one rule for interpreting a plural is required across both passages?",
        "Can the article distinction reported for On Flight 71–72 be dropped while retaining the maker distinction? Mark exactly what would require Greek evidence.",
        "Does a contrast between a single maker and many depend on counting agents, tasks or results? Compare the composite human and pure intellect.",
        "Can the contributions in the account of Proclus be aligned with Philo’s distinction between rational and mortal parts while preserving both bearer and product?",
        "How would the animal test change if a moral capacity were necessary for delegated work, rather than merely sufficient? Check plants independently.",
        "Which identification of a power with an external god first creates a conflict over divine sufficiency? Vary the proposed translation one relation at a time.",
        "Can the local evidence distinguish performing the same operation together from producing different parts of one whole? Give the least extra observation required.",
        "Can we replace the yes-or-no question about assistance with a smaller set of observations separating consultation, delegation and need across the readings?",
    ]),
    "grounds": ([TOPOLOGY, "tests/test_agreement_topology.py"], "agreement", [
        "Can we recover the replacement triangle by a short certificate for the kernel and cokernel without scanning all triples?",
        "Does the map from least grounds to verdicts detect every class representable by a single cycle throughout the presentation interval? Separate this from constant Betti number.",
        "Which of the six persistent witness patterns has a one-passage textual objection as strong as the wider Quicumque? Distinguish a formal filling from an attested one.",
        "Can the Gregory and Cyril additions interact once Anathema 3 supplies an independent Passion premise? Track the named cycles, including boundaries through other witnesses.",
        "What happens to the 431–451–553 cycle if the rational-soul policy is weakened uniformly at 451 and in Cyril? Compare withdrawal with a positive attribution.",
        "Does a consistently narrow rule for contextual changes of subject treat Leo and Gregory alike? Compute both the missing edges and the changed verdicts.",
        "Which clauses of 553 must stay together to witness a change of cycle? Split the council along the locally documented boundaries and test the induced map under merging.",
        "Does the transfer of birth from Word to child have the same effect as a grant at 553 on common grounds as well as verdicts?",
        "Can a single extra witness kill the verdict triangle while preserving the grounds triangle? Find the least sufficient supports and a counterexample to any weaker criterion.",
        "Which pair of elementary edits has the same endpoint but different intermediate classes? Compare paths through withdrawal and through enlargement.",
        "Can a support-side calculation detect the lost cycle without identifying supports that acquire the same supplier set? Retain the claim labels.",
        "How few document rows certify that the two triangles differ? Check the effect of deleting all other witnesses and then restoring each omitted supplier.",
    ]),
    "receiver": ([TOUCH, "sources/_reception/command-and-touch.json"], "reception", [
        "What if the relative clause in Opusculum 7 is read in light of the hands and voice in 8? Separate its effect on efficacy from its effect on designation.",
        "Can making a union manifest imply that the designated activity is the union? Test both directions against the reported exclusions in Opusculum 8.",
        "What survives when the two fire analogies preserve the bearer of burning but differ over identity of power?",
        "Can a common account of divine efficacy coexist with the proposed chronological change in the referent of Cyril’s singular?",
        "Which comparisons with Pyrrhus depend on taking an opponent’s formulation as a concession? Treat quoted and endorsed speech separately.",
        "If the chronology of the two early opuscula is left open, which developmental claims still have a distinguishing observation?",
        "Does the move from touch to Eucharistic reception require an independent bridge even if the account of the miracle is fixed?",
        "Which of the four receptions can tell two rules for transferring an activity from a person to the flesh apart?",
    ]),
}


def investigations(root):
    for group, (inputs, module, questions) in GROUPS.items():
        for i, question in enumerate(questions):
            yield f"{group}_{i + 1}", 99 - i, question, inputs, module, inputs[0]

    for case in sorted((root / "sources").glob("[0-9][0-9]-*/case.json")):
        source = case.relative_to(root).as_posix()
        study = f"docs/studies/{case.parent.name}.md"
        data = parse(case.read_bytes())
        for doc, record in data["documents"].items():
            inputs = [source, study, "sources/catalog.json"]
            yield (f"warrant_{doc}", 76,
                   f"For {doc}, which individual grant changes the most comparisons with other "
                   f"witnesses if it has to be inferred? Compare the complete signed closure and "
                   f"common premises separately. Relate the largest divergence or a proven tie "
                   f"to the actual clause and this question. {data['question']}",
                   inputs, "supports", study)
            if len(record["passages"]) > 1:
                yield (f"scope_{doc}", 72,
                       f"Does treating {doc} as one witness create an argument for which no "
                       "individual mapped passage suffices? Compare the documented passage units "
                       "with their union, including lost or gained agreements with other documents.",
                       inputs, "agreement", study)

    for entry in parse((root / "sources/catalog.json").read_bytes()):
        if not entry["document"]:
            continue
        key = entry["id"]
        yield (f"excerpt_{key}", 66,
               f"How much of the registered argument for {entry['document']} would a reader see "
               f"from the indexed fragment {key} alone? Contrast its grants with the full local "
               "mapping and find a minimal separating question or prove equality. Identify which "
               "contextual assumption in the gloss is most consequential.",
               ["sources/catalog.json", "docs/research/catalog-sufficiency.md"],
               "crosswalk", "docs/research/catalog-sufficiency.md")


# Explicit deliverables are separate from the experiments. A blocked investigation
# cannot prevent an unrelated implementation, and no task presumes a future API.
DEVELOPMENT = [
    ("sculptor", "patristics", GENESIS,
     "Lead from the divine plural to the sculptor’s self-address in marcellus 2.2.38. "
     "Reproduce the two hits in that section through the existing reader and check the surrounding "
     "quotation frame. Contrast an addressee with an external helper. Preserve the Greek edition."),
    ("agency", "plurals", GENESIS,
     "Represent speech, consultation, delegation, joint work and need in a small local model. "
     "Give an executable countermodel to delegation implying need from Philo and an objection from Cyril."),
    ("triangle_map", "agreement", TOPOLOGY,
     "Expose the inclusion calculation in the study as a reusable rank computation with a checkable "
     "representative for the lost cycle. Reject maps missing a face. Check the historical replacement."),
    ("receivers", "reception", TOUCH,
     "Separate evidence for an activity’s bearer from evidence for what the singular designates "
     "across the four acts of reception. Return a minimal bridge distinguishing two readings."),
    ("through", "Agreement", TOPOLOGY,
     "Prove the factorization criterion behind the persistence argument at the level of maps "
     "preserving boundaries. Show precisely what a nonboundary at the far end establishes."),
    ("verse_order", "plurals", BABEL,
     "Make the fixed verse predictions reproducible offline. Compare actual citation choices with "
     "the alternative singulars. Distinguish failure of order, change of verb and absence of evidence."),
    ("public_proof", "standpoints", "docs/research/common-ground.md",
     "Expose a minimal example of two readers accepting the same conclusion but sharing no "
     "accepted route. Report which extra rule acceptance would repair this and why."),
    ("partial", "Patterns", "docs/laws/Patterns.md",
     "Formalize a partial translation that preserves selected positive relations under composition. "
     "Exhibit the obstruction to reflecting dependence when only delegation is preserved."),
    ("subjects", "counting", "docs/research/count-bridges.md",
     "Show where counting participants and counting distinct operations yield different answers "
     "even for the same agents. Make the identity criterion and its coverage independently checkable."),
    ("reader_scope", "observations", "docs/research/observations.md",
     "Find a minimal incompatible family when a shared editorial convention ties together choices "
     "of human mind at 431 and 451. Compare with independent choices and preserve source labels."),
    ("quotations", "provenance", "docs/history/countervoice.md",
     "Trace a claim across an embedded quotation and an explicit rebuttal. Give a machine-checkable "
     "example showing which speaker attribution changes the conclusion, preserving source locators."),
    ("adequacy", "plurals", GENESIS,
     "Compare rebutting the several-gods objection with explaining the choice of a plural. "
     "Keep the audiences in Genesis Rabbah 8.9 separate and test what an illicit merger adds."),
    ("unfilled", "agreement", TOPOLOGY,
     "Produce a short independently replayable certificate for a nonboundary in the historical "
     "triangle. Check every triangle through other vertices and reject a certificate after a filling."),
    ("same_policy", "Sensitivity", "docs/research/alternative-grants.md",
     "Under explicit closure hypotheses, prove that commuting a premise intervention with a change "
     "of presentation suffices for equal final observations. Give a failure when the hypothesis drops."),
    ("consistency", "reception", TOUCH,
     "Compute which reported contrasts in Maximus survive all admissible reorderings of the two "
     "early works. Keep an undated comparison distinct from evidence of a change of mind."),
    ("collation", "collation", "docs/history/textual-limits.md",
     "Follow one documented textual uncertainty through two local readings to an exact change or "
     "proved invariance. Preserve edition, language and locator in a reproducible comparison."),
    ("support_sets", "supports", "docs/research/hidden-bridges.md",
     "Identify the first supplier condition broken by a trial rule and give a minimal labelled "
     "counterexample pool. Check the result by closing the individual documents independently."),
    ("coverage", "crosswalk", "docs/research/catalog-sufficiency.md",
     "Explain one unreachable grant in a catalog-only reconstruction by locating minimal missing "
     "passage units. Preserve alternatives tied for minimum without attributing the gloss to the text."),
    ("explanation", "Observations", "docs/research/observations.md",
     "Characterize when observing success at rebuttal suffices to recover success at explanation. "
     "Prove the factorization on the image and exhibit a finite obstruction using two audiences."),
    ("part_whole", "plurals", GENESIS,
     "Test the prediction about irrational animals for makers of parts and makers of a whole. "
     "Supply a minimal separating observation under both assumptions, retaining unassigned cases."),
    ("contexts", "Contextual", "docs/research/minimal-pool.md",
     "Prove a criterion for a summary to determine observations after both pooling and restriction "
     "to common grants. Locate the obstruction in an already derivable direct premise."),
    ("study_guide", "observations", "docs/research/README.md",
     "Connect the existing examples in one reproducible route through common arguments, editorial "
     "alternatives and loss of a named cycle. Test the comparisons a reader can make on that route."),
]


def paths(key, module, article):
    source = f"agda/{module}.agda" if module[0].isupper() else f"casaubon/{module}.py"
    return [source, article, f"tests/test_warrant_{key.replace('-', '_')}.py"]


def assignments(root, patch):
    for seed in parse((root / WARRANTS).read_bytes())["seeds"]:
        seed["key"] = "control_" + seed["key"]
        if patch:
            seed["followup_paths"] = paths(seed["key"], "agreement", TOPOLOGY)
        yield seed
    for key, priority, question, inputs, module, article in investigations(root):
        seed = dict(key=key, role="experiment", priority=priority, question=question,
                    inputs=inputs, accept=CHECK)
        if patch:
            seed["followup_paths"] = paths(key, module, article)
        yield seed
    if patch:
        for i, (key, module, article, goal) in enumerate(DEVELOPMENT):
            scope = paths(key, module, article)
            if module == "patristics":
                inputs = GREEK
            elif module == "plurals":
                inputs = [GENESIS, BABEL]
            else:
                inputs = [article, scope[0]]
            yield dict(key=key, role="implement", priority=100 - i // 2,
                       question=goal, paths=scope, inputs=inputs,
                       accept=[
                           "Give a reproducible example and a counterexample or limiting case. "
                           "Preserve the existing historical baseline and check against an independent control.",
                           "Make the reasoning inspectable in the existing article and regression test. "
                           "State exactly which step depends on an editorial assumption.",
                       ])


def definition(cid, hours, calls, jobs, *, patch=False, root=PACKAGE.parent):
    if calls < 2:
        raise ValueError("reserve at least one author and critic pair")
    work = sorted(assignments(root, patch), key=lambda seed: -seed["priority"])
    seeds = work[:calls // 2]
    limits = dict(jobs=jobs, calls=calls, wall_minutes=hours * 60, attempt_minutes=60,
                  max_tasks=calls, max_depth=4, max_children=2, retries=1, state_mib=32768)
    result = dict(id=cid, base="HEAD", autonomy="investigate", limits=limits,
                  objective=OBJECTIVE, seeds=seeds)
    if patch:
        result["autonomy"] = "patch"
        result["objective"] += "\n" + PATCH
        # Each individual seed further narrows these grants to three files.
        result["paths"] = ["tests", "docs/research", "docs/history", "docs/studies", "docs/laws",
                           *sorted({(s.get("paths") or s["followup_paths"])[0] for s in seeds})]
    policy.validate(result)
    for seed in seeds:
        for path in seed["inputs"]:
            if not (root / path).exists():
                raise ValueError(f"missing input for {seed['key']}: {path}")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--id", required=True)
    for flag in ("hours", "calls", "jobs"):
        parser.add_argument("--" + flag, type=int, required=True)
    parser.add_argument("--patch", action="store_true", help="include narrowly scoped implementation work")
    args = parser.parse_args()
    try:
        plan = definition(args.id, args.hours, args.calls, args.jobs, patch=args.patch)
    except ValueError as error:
        parser.error(str(error))
    json.dump(plan, sys.stdout, ensure_ascii=False, indent=2)
    print()


if __name__ == "__main__":
    main()
