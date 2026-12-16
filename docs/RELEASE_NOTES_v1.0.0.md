# VisionFlow DSH Plugin v1.0.0

First public release of the DeepSeek Harness plugin for VisionFlow Automator.

- npm package: `@gewehr-41/visionflow-dsh`
- License: MIT
- Repository: <https://github.com/Gewehr-41/visionflow-dsh>

## Included

- The `visionflow` MCP stdio adapter in `python/mcp_server.py`.
- The `visionflow-script-builder` skill.
- The full [AI play-then-record guide](AI先玩游戏再录制步骤指南.md).
- The [integration verification record](DSH_VisionFlow_实现与验证记录.md).
- MIT license and package metadata for publishing.

## Requirements

- Windows
- DSH 0.3.x
- VisionFlow Automator 0.6.1 or compatible 0.6.x running first
- Python 3.10+ available as `python`, or set `VISIONFLOW_PYTHON`

## Install

Install `@gewehr-41/visionflow-dsh` with the DSH plugin manager, or use
**Plugins → Add plugin** and select an extracted copy of this repository.

The plugin resolves its bundled adapter and skill files from the DSH profile
directory. For a local link or unusual profile layout, set `VISIONFLOW_HOME`
to the VisionFlow project directory; the compatibility fallback is described
in the README.

## Notes

The `1.0.0` version was already published to npm before this repository was
split out. The code and bundled adapter are the same; this repository adds the
standalone documentation, license and repository metadata for future releases.
