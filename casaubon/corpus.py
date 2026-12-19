"""Types and inference rules shared by the interpreter and proof generator.

A literal is a canonical ground term, optionally prefixed by !. The strings
below are input to both the Python engine and the typed Agda generator.
The claims are interpretive paraphrases. No source endorses the entire
rule system merely by being included here.
"""
from dataclasses import dataclass
from .registry import DOCS
from .rulecheck import validate_rules

SORTS = {
    "Person": ("father", "word", "spirit", "child", "mary"),
    "Nature": ("divine", "human"),
    "Axis": ("essences", "hypostases", "subjects", "natures", "naturalwills",
             "personalwills", "operations", "principles"),
    "Number": ("one", "two", "three"),
    "Image": ("icon",),
    "Faculty": ("intellect",),
    "Cult": ("veneration", "latria"),
}
PREDS = {
    "begotten": ("Person", "Person"),    # child, source
    "created": ("Person",),
    "priorabsence": ("Person",),         # before generation, he was not
    "beforeages": ("Person",),
    "sameessence": ("Person", "Person"),
    "sameperson": ("Person", "Person"),
    "proceeds": ("Person", "Person"),    # recipient, contributor
    "soleorigin": ("Person", "Person"),
    "jointorigin": ("Person", "Person", "Person"),
    "coworship": ("Person",),
    "count": ("Axis", "Number"),
    "requires": ("Faculty",),       # healing presupposes assumption
    "healed": ("Faculty",),
    "mind": ("Person",),
    "god": ("Person",),
    "born": ("Person", "Person", "Nature"),   # child, mother, respect
    "originates": ("Person", "Nature"),        # brings this nature into existence
    "suffered": ("Person", "Nature"),
    "crucified": ("Person", "Nature"),
    "theotokos": ("Person",),
    "christotokos": ("Person",),
    "assumed": ("Person", "Nature"),
    "union": (), "united": (), "fusion": (), "changed": (), "divided": (), "separated": (),
    "concord": (), "opposition": (),
    "depictable": ("Person", "Nature"),
    "represents": ("Image", "Person"),
    "permitted": ("Cult", "Image"),
    "honourreaches": ("Image", "Person"),
}


@dataclass(frozen=True)
class Rule:
    premises: tuple[str, ...]
    conclusion: str
    reason: str


SEVEN = ("325", "381", "431", "451", "553", "681", "787")

# Deliberately directional. No contraposition, explosion, or rule turning
# an absence of evidence into a denial. These are the only inferences.
RULES = {
    "healing": Rule(("requires(intellect)", "!mind(word)"), "!healed(intellect)",
                    "Gregory’s conditional, specialized to the human mind."),
    "birth": Rule(("sameperson(child,word)", "born(child,mary,human)"),
                  "born(word,mary,human)", "Change the subject name while keeping the respect."),
    "passion": Rule(("sameperson(child,word)", "suffered(child,human)"),
                    "suffered(word,human)", "Attribute the passion to the same subject in the flesh."),
    "cross": Rule(("crucified(word,human)",), "suffered(word,human)",
                  "Crucifixion in the flesh entails suffering in the flesh."),
    "united": Rule(("union", "!fusion", "!divided"), "united",
                   "This weak reading of one incarnate nature requires union without fusion or division."),
    "title": Rule(("born(word,mary,human)", "god(word)"), "theotokos(mary)",
                  "The title names the person Mary bore. The birth is human."),
    "jointfather": Rule(("jointorigin(spirit,father,word)",), "proceeds(spirit,father)",
                        "Read 'from' inclusively for this comparison."),
    "jointson": Rule(("jointorigin(spirit,father,word)",), "proceeds(spirit,word)",
                     "Record the Son's participation without adding a second principle."),
    "jointnotsole": Rule(("jointorigin(spirit,father,word)",), "!soleorigin(spirit,father)",
                         "Sole here excludes a contribution by the Son."),
    "solefather": Rule(("soleorigin(spirit,father)",), "proceeds(spirit,father)",
                       "An exclusive source is also a source."),
    "solenotson": Rule(("soleorigin(spirit,father)",), "!proceeds(spirit,word)",
                       "Exclusive source, under the stipulated sense of 'from'."),
    "solejoint": Rule(("soleorigin(spirit,father)",), "!jointorigin(spirit,father,word)",
                      "This exclusive reading excludes joint origin."),
    "honour": Rule(("represents(icon,word)", "permitted(veneration,icon)"),
                   "honourreaches(icon,word)",
                   "Read honour of this icon as directed to its prototype, per Nicaea II."),
}
# One exact count rules out every other count on that same axis.
for axis in SORTS["Axis"]:
    for n in SORTS["Number"]:
        for m in SORTS["Number"]:
            if n != m:
                RULES[f"{axis}{n.title()}Excludes{m.title()}"] = Rule(
                    (f"count({axis},{n})",), f"!count({axis},{m})",
                    "Distinct exact counts of the same thing are incompatible.")

# Check every alternative before a direct grant can short-circuit proof search.
# Keep RULES in declaration order for proof selection and Agda generation.
RULE_ORDER = validate_rules(RULES)
