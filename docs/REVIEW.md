# Portfolio review and publication notes

## Archive decisions

- The original `master` snapshot is used as the main implementation because it includes audience analytics. All original Python sources, shell scripts and GraphSurgeon patches from that snapshot are retained byte-for-byte, with three alternative USB scripts under `variants/`.
- The original README is preserved for attribution. The main README has been rewritten for an English-speaking technical portfolio.
- Excluded duplicate binary model files, TensorRT engine, UFF graph, compiled shared libraries, bytecode, original demo GIF and historical runtime JSON. Also excluded the academic PDF and presentation (the latter identifies four team members); those files remain in the original ZIPs.
- Added ignore rules for local recordings, model assets, generated files and session data. No new application code was introduced.
- No Git history was present in the ZIP files; the archive does not recreate commit history or attribute individual changes to a particular student. The team should confirm individual contributions and publication permission.

## Rights and provenance

The original upstream README names JardinRyu's Jetson Nano People Counting repo and references SORT and TensorRT demos. No license file was included in the submitted archives; the upstream counting repository reviewed did not display a license. The referenced SORT repository identifies GPL-3.0 and TensorRT demos identifies MIT for its own code, with additional component-specific licenses. References:

- https://github.com/JardinRyu/Jetson_Nano_People_Counting
- https://github.com/abewley/sort
- https://github.com/jkjung-avt/tensorrt_demos

A public upstream repository is not by itself proof that redistribution of every component is permitted. Before publishing source, establish the exact upstream revisions and applicable notices/licenses, comply with any relevant copyleft conditions, and confirm the team's and university's permissions. Do not claim sole authorship or apply an arbitrary license to the whole project. Keep the source archive private until these questions are resolved. A separate documentation-only README is supplied for a portfolio that does not distribute source code.

## Validation

- Verified the retained source files against the ZIP contents.
- Python syntax and shell syntax checked without executing installers.
- Tested the local JSON persistence helper using synthetic session data in a temporary directory.
- No GPU, Jetson hardware, camera, model build, benchmark or full inference test was available. No claimed FPS, accuracy or performance increase is included.
- Static review found that stale trackers may not expire correctly and the empty cumulative field starts as a list before the first recorded view. These original behaviors are documented rather than silently fixed. The two-second threshold indicates elapsed track time, not measured visual attention.
