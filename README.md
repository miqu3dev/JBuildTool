# JBuildTool
A minimal Java build tool that compiles and runs projects using JSON-based configuration.
=======
Java Build Tool (JBT)
======================

A simple command-line tool to compile and run Java projects using a JSON configuration file.

------------------------------------------------------------
FEATURES
------------------------------------------------------------

- Compile Java projects using javac
- Execute Java programs using java
- Support for:
  - Classpath configuration
  - Module-path configuration (Java modules)
  - JavaFX / external libraries
- JSON-based configuration
- Verbose mode for debugging commands

------------------------------------------------------------
CONFIGURATION FILE
------------------------------------------------------------

Default file:
    properties.json

You can also specify a custom file using:
    -f <file>

------------------------------------------------------------
JSON STRUCTURE
------------------------------------------------------------

Required fields:

src-path
    Base directory where Java source files are located.

src-code
    List of Java files to compile (searched inside src-path).

destination-class-path
    Output folder for compiled .class files.

main-class
    Fully qualified main class (used for execution).

dependencies
    Dependency configuration object.

------------------------------------------------------------

DEPENDENCIES
------------------------------------------------------------

enable
    Enable or disable dependency handling.

module-path-entry
    Java module system configuration.

    enable
        Enable module path support.

    path
        List of directories containing modules or libraries.

    add-modules
        List of Java modules to load (e.g. javafx.controls).

class-path-entry
    Traditional Java classpath configuration.

    enable
        Enable classpath support.

    path
        List of classpath directories or JAR files.

------------------------------------------------------------
USAGE
------------------------------------------------------------

Compile project:
    python tool.py -c

Run project:
    python tool.py -x

Verbose mode:
    python tool.py -c -v
    python tool.py -x -v

Use custom JSON file:
    python tool.py -c -f config.json

------------------------------------------------------------
ALIAS SETUP (Recommended)
------------------------------------------------------------

You can create a shell alias to simplify usage.

For Linux / macOS (bash/zsh):

    alias jbt="python /path/to/tool.py"

Then you can run:

    jbt -c
    jbt -x -v
    jbt -c -f config.json

To make it permanent, add the alias to:
    ~/.bashrc   or   ~/.zshrc

Then reload:

    source ~/.bashrc
    or
    source ~/.zshrc

------------------------------------------------------------
EXAMPLE WORKFLOW
------------------------------------------------------------

1. Configure properties.json
2. Compile:
       jbt -c
3. Run:
       jbt -x
4. Debug:
       jbt -c -v

------------------------------------------------------------
NOTES
------------------------------------------------------------

- This tool assumes Java (javac and java) is installed and available in PATH.
- Designed for small to medium Java projects.
- Module-path support is intended for Java 9+.
