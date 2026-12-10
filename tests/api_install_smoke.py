# -*- coding: utf-8 -*-
#
# Copyright (C) 2024 - 2026 Synopsys, Inc. and ANSYS, Inc. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
#
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Check that the toolkit API works when installed without the ``ui`` extra."""

import importlib
import importlib.util
import sys

API_MODULES = (
    "ansys.aedt.toolkits.radar_explorer",
    "ansys.aedt.toolkits.radar_explorer.backend.api",
    "ansys.aedt.toolkits.radar_explorer.rcs_visualization",
)

UI_ONLY_PACKAGES = ("PySide6", "flask")


def main() -> int:
    """Import the API modules and confirm the UI-only packages are absent."""
    installed_ui_packages = [name for name in UI_ONLY_PACKAGES if importlib.util.find_spec(name) is not None]
    if installed_ui_packages:
        print(f"UI-only packages are installed: {', '.join(installed_ui_packages)}")
        return 1

    for module in API_MODULES:
        importlib.import_module(module)
        print(f"Imported {module}")

    print("API-only installation works.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
