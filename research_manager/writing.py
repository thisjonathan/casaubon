"""Print a reviewable batch of dependent article revisions without touching campaign state."""

import argparse
import json
from pathlib import Path

from . import prose, reading


# Each brief names the difficulty a reader should be able to resolve after the edit.
BRIEFS = {
    "history": "Connect successive disputes through the changing sense of one. Explain why the later witness bears on the earlier question without assuming influence.",
    "language": "Show why counting, predication and identity demand different questions before introducing the formal vocabulary.",
    "history/nicomedia": "Reconstruct how the reader identifies the speaker of the order of exile despite the attribution in the edition headers.",
    "studies/01-nicaea": "Explain how reported speech affects the apparent agreement between Arius and Nicaea and how the two temporal qualifications differ.",
    "studies/02-hypostasis": "Follow the shift from substance to personal subsistence through the speakers’ attempted reconciliation.",
    "studies/03-constantinople": "Trace the step from worship to a claim about creaturehood and show what the later letter contributes.",
    "studies/04-ephesus": "Use the identity of the child to connect the title, divine origin and the attribution of suffering.",
    "studies/05-chalcedon": "Clarify why a shared rejection of fusion leaves the question of division to be argued separately.",
    "studies/06-one-nature": "Follow the rival senses of one through the evidence for union and the limits of the evidence from 553.",
    "studies/07-wills": "Explain how changing the bearer of a will differs from changing the witnesses admitted to the comparison.",
    "studies/08-images": "Follow the distinction between the object of veneration and the recipient of honour through the argument about the prototype.",
    "studies/09-florence": "Separate an inference about exclusivity from a numerical claim about principles.",
    "studies/10-premises": "Develop the difference between private commitments, common conclusions and the result of pooling through the argument about Mary.",
    "studies/11-counterpositions": "Make the grounds for attributing an objection the thread connecting the constructed clashes.",
    "studies/12-gregory": "Show how Gregory’s conditional about healing and his account of Christ’s human mind play different roles.",
    "studies/13-procession": "Explain why the evidence for the Son’s participation can vary while the interpretation of the numeral remains fixed.",
    "studies/14-restoration": "Keep the distinction between nature and individual will in view as the witnesses shift from scope to restoration and duration.",
    "research/attribution": "Show what a reader can infer about endorsement after losing the speaker labels.",
    "research/common-ground": "Relate the failure of shared premises to the difference between a displayed proof and all available proofs.",
    "research/error-correction": "Trace how the unit of transmission changes what can be recovered from damaged records.",
    "research/hidden-bridges": "Carry the question about distributed premises from Cyril through the proof of the bound and back to the constructed dialogue.",
    "research/minimal-pool": "Explain the lower bound in terms of what a partner can contribute and why allowing another grant need not raise it.",
    "research/minimal-questions": "Lead from what the examiner already knows to the value of adapting a later question.",
    "research/observations": "Use the effect of withholding a premise to explain which uncertainties the witness selection must survive.",
    "research/silent-pairs": "Connect the failure of a third witness to separate two readings with the success of a smaller intervention.",
    "research/theory": "Guide the reader from single-document answers through pooling and shared premises to the consequences of changing an interpretation.",
    "research/translation-loss": "Explain when reducing a verdict to one bit loses the information needed to recover a disagreement.",
    "research/witnesses": "Connect the puzzle about fusion and number to the combinatorial lower bound and the final qualification about silence.",
}

CRITERIA = [
    "Revise the existing article from opening to conclusion, including the prose around evidence and examples. Preserve its individual voice. Keep procedures in reproduction sections. Do not add another investigation, new attribution or new result.",
    "Preserve heading lines and order, block quotations, table rows, fenced blocks, display equations and link destinations exactly. Preserve inline quotations, translations, qualifications, attribution, numbers and formal claims. Check them against the pinned witnesses and tests. Only edit the named Markdown file.",
    "Run the relevant existing offline checks. In the report identify one passage whose reasoning became easier to follow, and explain why. The critic independently checks the evidence, traces the argument through the revised paragraphs, and identifies any material ambiguity or change of meaning. Literary judgments are human_judgment. No new tests, software changes or follow-up proposals in this assignment.",
]


def batch():
    seeds = []
    for stem, focus in BRIEFS.items():
        path = "docs/" + stem + ".md"
        name = stem.replace("/", "_").replace("-", "_")
        common = dict(role="implement", priority=100, paths=[path], inputs=[path])
        argument = "edit_argument_" + name
        seeds.append(dict(
            common, key=argument, question=f"Edit the argument of {path}. {focus}",
            accept=[
                "Rebuild the narrative as a research summary or paper. Open with the problem in its historical or mathematical setting and the substantive finding. Develop the reasons, evidence and plausible alternative in connected paragraphs. Give the reader a reason to move from one section to the next. Explain what the result changes and where its warrant ends."
            ],
        ))
        seeds.append(dict(
            common, key="edit_prose_" + name, depends_on=[argument],
            question=f"Line edit the revised {path} for continuity, precision and rhythm. {focus}",
            accept=[
                "Read each sentence in isolation for a definite claim, then in sequence for continuity. Track what a new reader knows at each change of example, speaker, or assumption. Supply the connection where it is needed. In the report identify a specific transition and what the preceding sentences let a reader infer. The critic independently checks the passage in context."
            ],
        ))
    return dict(name="scholarly-revision-v1", criteria=CRITERIA, seeds=seeds)


def context_batch(pages):
    """Schedule a single contextual reading per eligible file, busiest routes first."""
    routes = reading.incoming(pages)
    criteria = [
        "Check the title and opening and every linked section as independent entries. "
        "Orient a newcomer before a person, quotation, technical term, or symbol does work. "
        "State the question an example helps answer. Make the supplied evidence and the "
        "editor’s inferences distinguishable, especially at a change of speaker.",
        "Read the whole page in order, including the middle and the return from examples. "
        "Where a sentence needs information from later on, introduce the missing fact or "
        "change the order. Check each repair against its neighbours. Preserve sound prose "
        "and earlier reorganization. No generic preambles, duplicated summaries, or new research.",
        CRITERIA[1],
        "Check local sources and relevant offline examples independently. Editor and critic "
        "each identify one entry and a different transition by their wording and explain "
        "what a newcomer could know at each. Account for the linked sections inspected. "
        "Use human_judgment for literary choices. No software changes or follow-ups.",
    ]
    seeds = []
    for path in sorted(pages):
        if not prose.context_page(path):
            continue
        prose.inventory(pages[path])
        visitors = set().union(*routes[path].values())
        priority = 100 if "README.md" in visitors else min(95, 20 + len(visitors))
        seeds.append(dict(
            key=f"edit_context_{len(seeds) + 1:03d}", role="implement",
            inputs=[path], paths=[path], priority=priority,
            question=(
                f"Where does {path} ask readers to use information they have yet to receive? "
                "Edit those passages locally. Respect the page’s own audience and subject. "
                "A guide should explain what a reader can learn or do. A study should let "
                "a reader follow the argument and judge its limits."
            ),
            accept=["Read the revised page from each point of entry before comparing drafts."],
        ))
    return dict(name="contextual-precedence", criteria=criteria, seeds=seeds)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--context", action="store_true",
                        help="Plan one pass per eligible page from the repository root")
    args = parser.parse_args()
    plan = context_batch(reading.pages(Path.cwd(), "HEAD")) if args.context else batch()
    print(json.dumps(plan, ensure_ascii=False, indent=2))
