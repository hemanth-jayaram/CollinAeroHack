# Rubik's Cube Solver - Installation Guide

## Prerequisites

### System Requirements
- **Operating System**: Windows 10/11, macOS 10.14+, or Linux (Ubuntu 18.04+)
- **Python**: Python 3.8 or higher (3.9+ recommended)
- **Memory**: At least 4GB RAM (8GB recommended)
- **Storage**: At least 500MB free space
- **Internet**: Required for downloading dependencies

### Required Software
1. **Python 3.8+**: Download from [python.org](https://www.python.org/downloads/)
2. **Git** (optional): For cloning the repository
3. **C Compiler**: 
   - Windows: Visual Studio Build Tools or MinGW
   - macOS: Xcode Command Line Tools
   - Linux: GCC and build-essential

## Installation Steps

### 1. Clone or Download the Project
```bash
# Option 1: Clone with Git
git clone <repository-url>
cd CollinAeroHack

# Option 2: Download and extract ZIP file
# Extract to your desired location
```

### 2. Create Virtual Environment (Highly Recommended)
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Upgrade pip and install build tools
```bash
# Upgrade pip to latest version
python -m pip install --upgrade pip

# Install build tools
pip install wheel setuptools build
```

### 4. Install Dependencies (Comprehensive)
```bash
# Install all required packages with specific versions
pip install -r requirements.txt

# If you encounter issues, try installing in groups:
# Core dependencies
pip install pygame==2.5.2 numpy==1.24.3 cffi==1.15.1 future==0.18.3

# Scientific computing
pip install scipy==1.11.1 sympy==1.12 matplotlib==3.7.2

# Development tools
pip install pytest==7.4.0 black==23.7.0 flake8==6.0.0

# System utilities
pip install psutil==5.9.5 platform-utils==0.1.0

# Data handling
pip install six==1.16.0 more-itertools==10.1.0

# Performance and monitoring
pip install memory-profiler==0.61.0 line-profiler==4.1.1
```

### 5. Verify Installation
```bash
# Test core dependencies
python -c "import pygame; print('✓ Pygame installed successfully')"
python -c "import numpy; print('✓ NumPy installed successfully')"
python -c "import cffi; print('✓ CFFI installed successfully')"

# Test scientific computing
python -c "import scipy; print('✓ SciPy installed successfully')"
python -c "import matplotlib; print('✓ Matplotlib installed successfully')"

# Test development tools
python -c "import pytest; print('✓ PyTest installed successfully')"
python -c "import black; print('✓ Black formatter installed successfully')"

# Test system utilities
python -c "import psutil; print('✓ PSUtil installed successfully')"
```

## Running the Application

### Start the Solver
```bash
# Make sure virtual environment is activated
python main.py
```

### Alternative: Direct Python Execution
```bash
# If not using virtual environment
python3 main.py
```

## Troubleshooting

### Common Issues

#### 1. Pygame Installation Issues
**Problem**: `pygame` fails to install
**Solutions**: 
- **Windows**: Install Visual C++ Build Tools 2019 or later
- **macOS**: Install Xcode Command Line Tools: `xcode-select --install`
- **Linux**: `sudo apt-get install python3-pygame python3-dev`
- **Alternative**: Try `pip install pygame --pre`

#### 2. CFFI Compilation Issues
**Problem**: `cffi` fails to compile
**Solutions**:
- **Windows**: Install Visual Studio Build Tools with C++ workload
- **macOS**: Install Xcode Command Line Tools: `xcode-select --install`
- **Linux**: `sudo apt-get install build-essential python3-dev`
- **Alternative**: Try `pip install cffi --no-binary :all:`

#### 3. NumPy/SciPy Installation Issues
**Problem**: Scientific computing packages fail to install
**Solutions**:
- **Windows**: Install Intel MKL or use conda: `conda install numpy scipy`
- **macOS**: Use conda: `conda install numpy scipy`
- **Linux**: `sudo apt-get install python3-numpy python3-scipy`

#### 4. Memory Issues
**Problem**: Out of memory errors
**Solutions**:
- Close other applications
- Increase virtual memory (Windows)
- Use swap space (Linux/macOS)
- Install with `--no-cache-dir` flag

#### 5. Kociemba Import Issues
**Problem**: Kociemba solver not found
**Solutions**: 
- Ensure `kociemba-master/` directory is present
- The application will fall back to basic solver if kociemba is unavailable
- Try installing kociemba separately: `pip install kociemba`

#### 6. Display Issues
**Problem**: Window doesn't appear or graphics are corrupted
**Solutions**:
- Update graphics drivers
- Try running in windowed mode
- Check if pygame is properly installed
- Try different display backends

### Platform-Specific Solutions

#### Windows
```bash
# Install Visual C++ Build Tools
# Download from: https://visualstudio.microsoft.com/visual-cpp-build-tools/

# Alternative: Use conda
conda create -n rubiks python=3.9
conda activate rubiks
conda install pygame numpy scipy
pip install -r requirements.txt
```

#### macOS
```bash
# Install Xcode Command Line Tools
xcode-select --install

# Alternative: Use Homebrew
brew install python3
brew install sdl2 sdl2_image sdl2_mixer sdl2_ttf

# Alternative: Use conda
conda create -n rubiks python=3.9
conda activate rubiks
conda install pygame numpy scipy
pip install -r requirements.txt
```

#### Linux (Ubuntu/Debian)
```bash
# Install system dependencies
sudo apt-get update
sudo apt-get install -y build-essential python3-dev python3-pip
sudo apt-get install -y libsdl2-dev libsdl2-image-dev libsdl2-mixer-dev libsdl2-ttf-dev
sudo apt-get install -y python3-numpy python3-scipy python3-matplotlib

# Install Python packages
pip3 install -r requirements.txt
```

#### Linux (CentOS/RHEL/Fedora)
```bash
# Install system dependencies
sudo yum groupinstall "Development Tools"
sudo yum install python3-devel SDL2-devel SDL2_image-devel SDL2_mixer-devel SDL2_ttf-devel

# Install Python packages
pip3 install -r requirements.txt
```

## Performance Optimization

### For Low-End Systems
```bash
# Install minimal dependencies only
pip install pygame==2.5.2 numpy==1.24.3 cffi==1.15.1 future==0.18.3
```

### For High-End Systems
```bash
# Install all dependencies for maximum performance
pip install -r requirements.txt
```

## File Structure
```
CollinAeroHack/
├── main.py                 # Main application entry point
├── cube_selector.py        # Cube selection interface
├── cube.py                 # 3x3 cube implementation
├── cube_2x2.py            # 2x2 cube implementation
├── cube_4x4.py            # 4x4 cube implementation
├── visualizer.py          # 3x3 visualizer
├── visualizer_2x2.py      # 2x2 visualizer
├── visualizer_4x4.py      # 4x4 visualizer
├── solver.py              # 3x3 solver (Kociemba)
├── solver_2x2.py          # 2x2 solver
├── solver_4x4.py          # 4x4 solver
├── requirements.txt        # Python dependencies (comprehensive)
├── INSTALLATION.md        # This installation guide
├── README.md              # Project documentation
├── kociemba-master/       # Kociemba solver library
└── .venv/                 # Virtual environment (created during setup)
```

## Dependencies Summary

### Core Dependencies (Essential)
- **pygame==2.5.2**: GUI and graphics rendering
- **numpy==1.24.3**: Scientific computing for algorithms
- **cffi==1.15.1**: C Foreign Function Interface for kociemba
- **future==0.18.3**: Python 2/3 compatibility

### Scientific Computing
- **scipy==1.11.1**: Advanced scientific algorithms
- **sympy==1.12**: Symbolic mathematics
- **matplotlib==3.7.2**: Plotting and visualization

### Development Tools
- **pytest==7.4.0**: Testing framework
- **black==23.7.0**: Code formatting
- **flake8==6.0.0**: Code linting
- **mypy==1.5.1**: Type checking

### System Utilities
- **psutil==5.9.5**: System monitoring
- **platform-utils==0.1.0**: Platform detection
- **memory-profiler==0.61.0**: Memory usage monitoring

### Data Handling
- **six==1.16.0**: Python 2/3 compatibility utilities
- **more-itertools==10.1.0**: Extended iteration tools
- **ujson==5.8.0**: Fast JSON processing

### Built-in Modules Used
- **pickle**: Data serialization
- **logging**: Logging functionality
- **collections**: Data structures (deque, defaultdict)
- **random**: Random number generation
- **time**: Time utilities
- **sys/os**: System utilities
- **copy**: Object copying
- **math**: Mathematical functions

## Support

If you encounter any issues:
1. Check the troubleshooting section above
2. Ensure all dependencies are installed correctly
3. Verify Python version is 3.8 or higher
4. Try running in a fresh virtual environment
5. Check system requirements and available memory
6. Try installing dependencies in smaller groups
7. Use conda as an alternative to pip if needed 