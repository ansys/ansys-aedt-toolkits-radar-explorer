.. image:: https://raw.githubusercontent.com/ansys/ansys-aedt-toolkits-radar-explorer/main/doc/source/_static/banner.svg
   :alt: Radar Explorer Toolkit: import a geometry, define the radar scenario and explore RCS, range, waterfall and ISAR results in AEDT.
   :width: 100%

Radar Explorer Toolkit
======================

|pyansys| |pypi| |PyPIact| |PythonVersion| |Nightly| |coverage| |Apache| |ruff|

.. |pyansys| image:: https://img.shields.io/badge/Py-Ansys-ffc107.svg?logo=data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAIAAACQkWg2AAABDklEQVQ4jWNgoDfg5mD8vE7q/3bpVyskbW0sMRUwofHD7Dh5OBkZGBgW7/3W2tZpa2tLQEOyOzeEsfumlK2tbVpaGj4N6jIs1lpsDAwMJ278sveMY2BgCA0NFRISwqkhyQ1q/Nyd3zg4OBgYGNjZ2ePi4rB5loGBhZnhxTLJ/9ulv26Q4uVk1NXV/f///////69du4Zdg78lx//t0v+3S88rFISInD59GqIH2esIJ8G9O2/XVwhjzpw5EAam1xkkBJn/bJX+v1365hxxuCAfH9+3b9/+////48cPuNehNsS7cDEzMTAwMMzb+Q2u4dOnT2vWrMHu9ZtzxP9vl/69RVpCkBlZ3N7enoDXBwEAAA+YYitOilMVAAAAAElFTkSuQmCC
   :target: https://docs.pyansys.com/
   :alt: PyAnsys

.. |pypi| image:: https://img.shields.io/pypi/v/ansys-aedt-toolkits-radar-explorer.svg?logo=python&logoColor=white
   :target: https://pypi.org/project/ansys-aedt-toolkits-radar-explorer/

.. |PyPIact| image:: https://static.pepy.tech/badge/ansys-aedt-toolkits-radar-explorer/month
   :target: https://www.pepy.tech/projects/ansys-aedt-toolkits-radar-explorer

.. |PythonVersion| image:: https://img.shields.io/badge/python-3.12+-blue.svg
   :target: https://www.python.org/downloads/

.. |Nightly| image:: https://github.com/ansys/ansys-aedt-toolkits-radar-explorer/actions/workflows/nightly.yml/badge.svg
   :target: https://github.com/ansys/ansys-aedt-toolkits-radar-explorer/actions/workflows/nightly.yml

.. |coverage| image:: https://codecov.io/gh/ansys/ansys-aedt-toolkits-radar-explorer/branch/main/graph/badge.svg
   :target: https://codecov.io/gh/ansys/ansys-aedt-toolkits-radar-explorer

.. |Apache| image:: https://img.shields.io/badge/License-Apache%202.0-blue.svg
   :target: https://opensource.org/licenses/Apache-2.0

.. |ruff| image:: https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json
   :target: https://github.com/astral-sh/ruff
   :alt: Ruff

The **Radar Explorer Toolkit** sets up, solves and postprocesses radar simulations in
`Ansys Electronics Desktop <https://www.ansys.com/products/electronics>`_ (AEDT) with the
SBR+ solver. Load a design or import a CAD model, define the incident wave and radar mode,
then explore RCS, range profiles, waterfall plots and 2D/3D ISAR images in 3D. Use it from
the desktop app or from Python. It requires AEDT 2025 R2 or later.

.. list-table::
   :widths: 50 50

   * - .. image:: https://raw.githubusercontent.com/ansys/ansys-aedt-toolkits-radar-explorer/main/doc/source/_static/import_geometries_loaded.png
          :alt: Car CAD model imported into the toolkit 3D view

       **Import a design or geometry**
     - .. image:: https://raw.githubusercontent.com/ansys/ansys-aedt-toolkits-radar-explorer/main/doc/source/_static/incident_wave.png
          :alt: Incident wave settings with a preview of the plane wave around the car

       **Define the radar scenario**
   * - .. image:: https://raw.githubusercontent.com/ansys/ansys-aedt-toolkits-radar-explorer/main/doc/source/_static/rcs_3d_car.png
          :alt: 3D RCS line plot overlaid on the car model

       **Plot RCS in 3D**
     - .. image:: https://raw.githubusercontent.com/ansys/ansys-aedt-toolkits-radar-explorer/main/doc/source/_static/isar_2d_3d_car.png
          :alt: 2D ISAR image under the car model

       **Generate ISAR images**

Get started
~~~~~~~~~~~

Download the installer
----------------------

The easiest way to use the toolkit is the ready-to-run installer. Each
`release <https://github.com/ansys/ansys-aedt-toolkits-radar-explorer/releases/latest>`_ includes:

* **Windows**: ``Radar-Explorer-Toolkit-Installer-windows.exe``
* **Ubuntu 22.04**: ``Radar-Explorer-Toolkit-Installer-ubuntu_22_04.zip``
* **Ubuntu 24.04**: ``Radar-Explorer-Toolkit-Installer-ubuntu_24_04.zip``

On Windows, run the installer and launch **Radar Explorer Toolkit** from the Start menu. On
Ubuntu, unzip the archive, run ``./installer.sh`` and launch **Radar Explorer Toolkit** from the
applications menu. The `installation guide <https://aedt.radar.explorer.toolkit.docs.pyansys.com/version/stable/getting_started/installation.html>`_
lists the Linux prerequisites.

Install from PyPI
-----------------

To use the toolkit from Python, install it with `uv <https://docs.astral.sh/uv/>`_ in a virtual
environment:

.. code:: bash

   uv venv
   uv pip install ansys-aedt-toolkits-radar-explorer
   uv run python -m ansys.aedt.toolkits.radar_explorer.run_toolkit   # desktop app

Run from source
---------------

To modify the toolkit, clone the repository and let `uv <https://docs.astral.sh/uv/>`_ create the
``.venv`` virtual environment with the development dependencies:

.. code:: bash

   git clone https://github.com/ansys/ansys-aedt-toolkits-radar-explorer
   cd ansys-aedt-toolkits-radar-explorer
   uv sync --group dev

Launch the desktop app from ``src/ansys/aedt/toolkits/radar_explorer/run_toolkit.py``:

.. code:: bash

   uv run python src/ansys/aedt/toolkits/radar_explorer/run_toolkit.py

To run the commands without ``uv run``, activate the environment first with
``source .venv/bin/activate`` on Linux or ``.venv\Scripts\activate`` on Windows.

See the `documentation <https://aedt.radar.explorer.toolkit.docs.pyansys.com>`_ for the user guide,
examples and API reference. Report bugs and request features on the `Issues <https://github.com/ansys/ansys-aedt-toolkits-radar-explorer/issues>`_
page, or ask questions in the `Ansys Developer forum <https://discuss.ansys.com/>`_.

License
~~~~~~~
Apache-2.0 licensed. Using the toolkit requires a legally licensed copy of AEDT. See
`SECURITY.md <https://github.com/ansys/ansys-aedt-toolkits-radar-explorer/blob/main/SECURITY.md>`_ for supported versions and how to report
vulnerabilities.
