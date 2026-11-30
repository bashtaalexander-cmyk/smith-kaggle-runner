from __future__ import annotations

from pathlib import Path
from typing import Iterable


def module_is_from_checkout(
    module_file: str | None,
    checkout: Path,
    *,
    namespace_locations: Iterable[str] = (),
) -> tuple[bool, str]:
    """Fail closed unless the imported module resolves inside the checkout."""
    root = checkout.resolve()
    if module_file:
        path = Path(module_file).resolve()
        return (path.is_relative_to(root), "local_file" if path.is_relative_to(root) else "outside_checkout")

    locations = [Path(location).resolve() for location in namespace_locations]
    if not locations:
        return False, "module_origin_unknown"
    if all(location.is_relative_to(root) for location in locations):
        return True, "local_namespace"
    return False, "namespace_outside_checkout"
