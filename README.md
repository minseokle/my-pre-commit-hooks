# hook-repo

Shared `pre-commit` hooks for STM32/CMake projects.

## Hooks

- `clang-format-core`: runs `clang-format -i -style=file` on staged C headers/sources.
- `cmake-debug-build`: configures and builds the current repository with the `Debug` preset.
- `host-unit-tests`: runs a repository-local test script, defaulting to `tools/run-host-tests.sh`.

## Example

```yaml
repos:
  - repo: git@github.com:minseokle/my-pre-commit-hooks.git
    rev: v0.1.3
    hooks:
      - id: clang-format-core
      - id: cmake-debug-build
      - id: host-unit-tests
        files: ^(Core/Inc/(as5600|can|foc|math_ops|position_sensor|user_config)\.h|Core/Src/(as5600|can|foc|math_ops)\.c|tests/|tools/run-host-tests\.sh|\.pre-commit-config\.yaml)$
```
