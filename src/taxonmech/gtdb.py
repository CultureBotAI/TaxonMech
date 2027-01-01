"""Display GTDB inventory labels without losing their disambiguation suffixes."""
import re


def gtdb_label(local: str) -> str:
    """Decode the species-name separator and retain rank and split suffixes."""
    if not local.startswith("s__"):
        return local
    name = local.removeprefix("s__")
    provisional = name.startswith(("Candidatus_", "Candidatus "))
    if provisional:
        name = name[len("Candidatus_"):]
    if " " not in name:
        name = re.sub(r"_(?=[a-z])", " ", name, count=1)
    return "s__" + ("Candidatus " if provisional else "") + name
