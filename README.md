# hook-repo

Shared `pre-commit` hooks for STM32/CMake projects.

## Hooks

- `clang-format-core`: runs `clang-format -i -style=file` on staged C headers/sources.
- `cmake-debug-build`: configures and builds the current repository with the `Debug` preset.

## Example

```yaml
repos:
  - repo: git@github.com:minseokle/my-pre-commit-hooks.git
    rev: v0.1.2
    hooks:
      - id: clang-format-core
      - id: cmake-debug-build
```
