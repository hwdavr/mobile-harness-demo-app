"""Declarative interventions, including dependencies of the repository workflow."""

from .registry import ID, require, strings, versioned


def validate_components(components):
    require(isinstance(components, dict) and components, "Missing component registry")
    for name, component in components.items():
        require(ID.fullmatch(name) and isinstance(component.get("description"), str), f"Invalid component {name}")
        deps = component.get("requires", [])
        require(strings(deps, nonempty=False) and set(deps) <= components.keys() - {name},
                f"Invalid dependencies for {name}")
        require(component.get("status") in {"implemented", "coupled", "unavailable"},
                f"Missing implementation status for {name}")

    def visit(name, ancestors):
        require(name not in ancestors, f"Dependency cycle involving {name}")
        for dependency in components[name].get("requires", []):
            visit(dependency, ancestors | {name})

    for name in components:
        visit(name, set())


def validate_profile(profile):
    versioned(profile, "profile")
    require(strings(profile.get("components"), nonempty=False), "Invalid profile components")
    require(len(set(profile["components"])) == len(profile["components"]), "Duplicate profile components")
    require(profile.get("knowledge") in {"project", "engineering"}, "Unknown knowledge policy")
    require(profile.get("implementation") in {"overlay", "repository"}, "Unknown profile implementation")


def resolve(profile, components, *, enable=(), disable=()):
    selected = (set(profile["components"]) | set(enable)) - set(disable)
    require((selected | set(disable)) <= components.keys() and not set(enable) & set(disable),
            "Unknown or conflicting component intervention")
    for name in sorted(selected):
        cfg = components[name]
        require(cfg["status"] != "unavailable", f"{name} is unavailable in this harness revision")
        missing = set(cfg.get("requires", [])) - selected
        require(not missing, f"{name} requires {', '.join(sorted(missing))}")
        require(cfg["status"] != "coupled" or profile["implementation"] == "repository",
                f"{name} requires the repository workflow")
    if profile["implementation"] == "repository":
        require({"skills", "rules", "rule-resolver", "risk-routing", "structured-planning",
                 "workflow", "verification", "ui-verification", "harness-state",
                 "independent-evaluator", "repair-loop"} <= selected,
                "Requested ablation is coupled to repository workflow and cannot be isolated")
    require(("rules" in selected) == (profile["knowledge"] == "engineering"),
            "Rules and engineering knowledge must be declared together")
    return {**profile, "components": sorted(selected),
            "intervention": {"enabled": sorted(enable), "disabled": sorted(disable)}}


def instructions(profile, task):
    on = set(profile["components"])
    if profile["implementation"] == "repository":
        return "Follow the checked-in repository workflow and approval boundaries."
    lines = []
    if "skills" in on:
        lines.append("Consult relevant project skills in .agents/skills and the platform skill directory.")
    if "rules" in on:
        lines.append("Engineering rules are under .agents/rules and the platform rule directory.")
    if "risk-routing" in on:
        lines.append("Classify task and integration risk and choose verification proportional to the risk.")
    if "rule-resolver" in on and task["platform"] in {"android", "ios"}:
        lines.append(f"Use python3 harness/scripts/resolve-rules.py --platform {task['platform']} "
                     "with relevant rule IDs to locate applicable rules.")
    if "structured-planning" in on:
        lines.append("Record requirements, dependencies, risks, reuse, and the verification strategy before work.")
    if "verification" in on:
        lines.append("Run relevant application verification before finishing and report the observed outcome.")
    if "ui-verification" in on:
        lines.append("For UI behavior, execute targeted on-device verification when available.")
    return "\n".join(lines)
