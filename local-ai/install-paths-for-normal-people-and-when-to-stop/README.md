# What is the easiest way to install llama.cpp on your computer?

> Companion code for [What is the easiest way to install llama.cpp on your computer?](https://analyticsmadesimple.com/tutorials/install-paths-for-normal-people-and-when-to-stop/) on Analytics Made Simple.

## Files

- [`commands_1.sh`](./commands_1.sh)
- [`commands_2.sh`](./commands_2.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Tier 1: the one-minute path that covers almost everyone

On a Mac, Homebrew, the most common package manager for macOS, keeps an official, up-to-date version of llama.cpp ready to go. That one install gives you the command-line chat tool, the web server, the tools for shrinking model files, and benchmarking tools. Run one command in your terminal (the text window where you type commands):

```bash
# Install official pre-compiled llama.cpp suite on macOS
brew install llama.cpp

# Verify installation and active compiler flags
llama-cli --version
```

Homebrew detects your exact Mac chip and installs a version already built for Apple's graphics acceleration. Run a model through it, and your Mac's shared memory and graphics cores kick in automatically, with no setup required. One command, and you are done.

## Tier 3: building it yourself, only when you need to

The good news: building it yourself is simple, because the project follows a standard, well-documented build system called CMake. You just need a C++ compiler, such as Clang or GCC (the GNU Compiler Collection, a free tool that turns code into a working program), Git (the tool that downloads the project's code), and CMake itself, version 3.14 or newer.

```bash
# Step 1: Clone the repository with submodules
git clone https://github.com/ggml-org/llama.cpp
cd llama.cpp

# Scenario A: Standard CPU Build (Auto-detects AVX/AVX2/AVX-512/NEON)
cmake -B build
cmake --build build --config Release -j$(nproc)

# Scenario B: Nvidia CUDA GPU Build (Requires nvcc and CUDA Toolkit)
cmake -B build -DGGML_CUDA=ON
cmake --build build --config Release -j$(nproc)

# Scenario C: Apple Silicon Metal Build (Default on macOS)
cmake -B build -DGGML_METAL=ON
cmake --build build --config Release -j$(sysctl -n hw.logicalcpu)
```

Once the build finishes, the finished programs sit inside a folder called build/bin/. Test them right away by running the version command. If you want to keep using them, you can link them into a folder your system already checks whenever you type a command.

---

Full explanation: [What is the easiest way to install llama.cpp on your computer?](https://analyticsmadesimple.com/tutorials/install-paths-for-normal-people-and-when-to-stop/)
