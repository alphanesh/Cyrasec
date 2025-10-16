# Third-Party Tools & Licenses

This project integrates with external security tools. They are **not bundled** here and must be installed separately.

1. **dirsearch** — Web path discovery (License: **GPL**).  
   - Install from its official repository or your package manager.  
   - We do **not** vendor dirsearch to avoid license conflicts. If you bundle it, include its GPL license and keep it clearly separated.

2. **nuclei** — Template-based vulnerability scanner by ProjectDiscovery (License: **MIT**).  
   - Install from official releases or package managers.  
   - You may distribute Nuclei binaries via GitHub **Releases**, keeping the MIT license intact.

> Compliance reminder: If you redistribute builds that contain these tools, you must comply with each tool’s license (include license text, attribution, and source access where required).
