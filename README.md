## SAMSON

----------------------
SAMSON is a quantitative maritime collision frequency model framework developed at MARIN.
Development is primarily conducted internally at MARIN, with this repository serving as a public-facing mirror and collaboration point.
The source code, tests and documentation are publicly available. 
Development is primarily conducted internally at MARIN, 
and some internal development tools and workflows are not included in this repository.

## Documentation
The SAMSON documentation is available online:

https://maritimeresearchinstitutenetherlands.github.io/SAMSON

## Project Status
v2026.0 is the first release of the new SAMSON implementation. 
The software includes verified exposure-model implementations, 
documentation and example studies. Users remain responsible for 
evaluating the suitability of the selected traffic representation, 
model assumptions and input data for their application.

## Contributing
SAMSON is primarily developed internally at MARIN, but external contributions are welcome.

You are free to:
- Open issues to report bugs or request features
- Submit pull requests to propose changes

When reporting a bug, contributors are expected to provide a branch containing a test
that reproduces the issue and fails with the current implementation. You can add your
test in the `tests` section.

The corresponding GitHub issue should include a link to the 
branch and a description of the problem.

Please note:
- Pull requests are reviewed on a best-effort basis
- Contributions may be adapted, partially used, or integrated internally (e.g. via cherry-picking)
- Submission of a pull request does not guarantee inclusion in the main codebase
- By submitting a contribution, you agree that your contributions will be licensed under the EUPL v1.2.

## Support

- For general questions and guided support: samsonsupport@marin.nl
- For bugs and feature requests: please use GitHub Issues

# Building the Code on Windows

1- Install CMAKE: 

- Download zipped version  4.3.1 or later version CMAKE. [Link](https://cmake.org/download/)

- Add unzipped folder to PATH environment variable.

2- Install vcpkg dependency management tool by following the official instructions (see [Link](https://github.com/microsoft/vcpkg?tab=readme-ov-file#quick-start-windows)).
- Set the installation path of vcpkg to VCPKG_ROOT environment variable.

3- Project needs an install directory for created libraries, header files and some other files:
- Create a folder anyplace suitable for you
- Set SAMSON_INSTALL_PATH environment variable to the folder path
- Add SAMSON_INSTALL_PATH to PATH environment variable. You will need this while running test cases to find shared libraries. 

4- Open CMAKE gui and set followings:
- 'Where is the source code' to the project folder (the folder where you find this readme file)
- 'Preset' to 'default'.
- 'Where to build binaries' to '[project folder]/build'. This will create the build folder.


5- Click Configure and then Generate to create a visual studio project

6- Check the build folder you must see 'SamsonCore.sln'. This is the main project where you should open to build the project.

7- Open the project in Microsoft Visual Studio

8- When you open the project you will see "CMakePredefinedTargets" you need to build "ALL_BUILD" and then build "INSTALL". Now your project is ready for unit test execution.

9- Adding "_tests" to the module project names is the current convention for unit test projects. Unit test projects are created alongside the modules."SamsonCore" is the main module and "SamsonCore_Test" is the unit test project for it. You will see other unit tests alongside module projects. "trafficdb_tests" is a good start point to develop familiarity.


# Running Samson CLI 
Samson CLI is a command line tool designed to showcase the capabilities of Samson. A basic example study is provided in SAMSON/CLI/Sample. To run Samson CLI for this example, locate SamsonCLI.exe, navigate to SAMSON/CLI/Sample and execute:
```bash
 .\SamsonCLI.exe --config-yaml "config.yaml" --actions "actions.txt"
```

## License

This project is licensed under the European Union Public Licence (EUPL) v1.2.

You may not use this work except in compliance with the Licence.
You may obtain a copy of the Licence at:

https://eupl.eu/1.2/en/

See the LICENSE file for the full text.
