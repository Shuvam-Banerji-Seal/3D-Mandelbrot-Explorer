# 🌌 3D/4D Mandelbrot Explorer v2.0

**An interactive web-based explorer for visualizing the Mandelbrot set in 3D and 4D!**

Explore the mesmerizing complexity of the Mandelbrot set through a modern Flask web interface with real-time rendering. This enhanced version supports both traditional 3D complex Mandelbrot sets and revolutionary 4D quaternion Mandelbrot sets with interactive parameter controls, multiple color schemes, and animation capabilities.

## ✨ Features

- 🎨 **Modern Web Interface**: Beautiful, responsive Flask web application
- 🔢 **Dual Rendering Modes**: 
  - 3D Complex Mandelbrot (traditional z² + c)
  - 4D Quaternion Mandelbrot (4-dimensional extension)
- 🎬 **Animation Support**: Generate rotating GIF animations
- ⚡ **Real-time Controls**: Interactive parameter adjustment
- 🎨 **Multiple Color Schemes**: 8+ beautiful colormaps
- 💾 **Download Capability**: Save your renders as PNG images
- 📊 **Metadata Display**: View render information and parameters
- ⌨️ **Keyboard Shortcuts**: Quick access to common actions
- 🚀 **UV Package Management**: Fast, modern Python dependency management

## 🚀 Quick Start

### Prerequisites

### Prerequisites

- Python 3.12 or higher
- UV package manager (will be auto-installed if not present)
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Installation & Launch

1. **Clone the repository:**
```bash
git clone https://github.com/Shuvam-Banerji-Seal/3D-Mandelbrot-Explorer.git
cd 3D-Mandelbrot-Explorer
```

2. **Launch the application:**
```bash
./run.sh
```

That's it! The script will automatically:
- Install UV if needed
- Set up the virtual environment
- Install all dependencies
- Launch the Flask web server

3. **Open your browser:**
Navigate to `http://localhost:5000`

### Alternative Launch Methods

**Manual launch with UV:**
```bash
uv sync
uv run python app.py
```

**Traditional Python (after installing UV):**
```bash
uv sync
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
python app.py
```

## 📖 Usage Guide

### Web Interface

The web interface provides an intuitive control panel with the following options:

#### Rendering Parameters

- **Render Type**: Choose between 3D Complex or 4D Quaternion Mandelbrot
- **Resolution**: Adjust image quality (200-800 pixels)
- **Max Iterations**: Control detail level (20-300 iterations)
- **Zoom Level**: Zoom into interesting regions (0.5x-10x)
- **Center Coordinates**: Navigate the complex plane
- **Rotation & Elevation**: Adjust 3D viewing angles
- **Color Scheme**: Select from 8 beautiful colormaps

#### Actions

- **🎨 Render**: Generate a single 3D visualization
- **🎬 Animate**: Create a rotating GIF animation
- **💾 Save Image**: Download the current render
- **↺ Reset**: Restore default parameters

### Keyboard Shortcuts

- `Ctrl/Cmd + Enter` - Render
- `Ctrl/Cmd + S` - Save Image
- `Ctrl/Cmd + R` - Reset parameters

### Command Line Options

The `run.sh` script supports multiple commands:

```bash
./run.sh run        # Start the web application (default)
./run.sh install    # Install dependencies only
./run.sh clean      # Clean up virtual environment and cache
./run.sh update     # Update all dependencies
./run.sh test       # Run a quick test render
./run.sh help       # Show help message
```

## 🧮 Mathematical Background

### The Mandelbrot Set

The Mandelbrot set is a set of complex numbers that produce fascinating fractal patterns. It is defined as the set of all complex numbers \( c \) for which the sequence:

\[ z_{n+1} = z_n^2 + c \]

starting with \( z_0 = 0 \), does not diverge to infinity.

### 3D Visualization

In our 3D visualization:
- **X-axis**: Real part of complex number
- **Y-axis**: Imaginary part of complex number  
- **Z-axis**: Number of iterations before escape (or max iterations if in set)

This creates a mountainous landscape where:
- Deep valleys represent points inside the set
- Peaks represent points that quickly escape
- The boundary shows the intricate fractal structure

### 4D Mandelbrot (Quaternion)

The 4D version extends the Mandelbrot set to **quaternion space**:

A quaternion is: \( q = a + bi + cj + dk \)

Where i, j, k are imaginary units with:
- \( i^2 = j^2 = k^2 = -1 \)
- \( ij = k, jk = i, ki = j \)

The iteration becomes: \( q_{n+1} = q_n^2 + c \)

We visualize a 2D slice (where j=0, k=0) to see this 4-dimensional structure in 3D space.

## 🏗️ Project Structure

```
3D-Mandelbrot-Explorer/
├── app.py                 # Flask web application
├── mandelbrot_engine.py   # Core rendering engine (3D/4D)
├── mandelbrot.py          # Original standalone script
├── run.sh                 # Launch script
├── pyproject.toml         # UV project configuration
├── templates/
│   └── index.html         # Web interface template
├── static/
│   ├── css/
│   │   └── style.css      # Stylesheets
│   ├── js/
│   │   └── app.js         # Frontend JavaScript
│   └── renders/           # Generated images (gitignored)
└── README.md
```

## 🔧 Technical Details

### Dependencies

- **Flask 3.1+**: Web framework
- **NumPy 2.3+**: Numerical computations
- **Matplotlib 3.10+**: Visualization and rendering
- **Pillow 12.0+**: Image processing for animations
- **Numba 0.62+**: JIT compilation for performance (optional)

### Performance Optimization

- Vectorized NumPy operations for faster computation
- Smooth iteration coloring for better visuals
- Adjustable resolution for speed vs. quality tradeoff
- Efficient image buffering with BytesIO

### API Endpoints

- `GET /` - Main web interface
- `POST /api/render` - Generate single render
- `POST /api/animate` - Generate animated GIF
- `GET /health` - Health check endpoint

## 🎨 Color Schemes

Available colormaps:
- **Viridis**: Blue to yellow (perceptually uniform)
- **Plasma**: Purple to yellow
- **Inferno**: Black to yellow
- **Magma**: Black to white
- **Cool**: Cyan to magenta
- **Hot**: Black to red to yellow
- **Twilight**: Purple to blue cyclic
- **Turbo**: Rainbow spectrum

## 📝 Original Script

The original standalone `mandelbrot.py` script is still included for reference and can be run independently:

```bash
uv run python mandelbrot.py
```

This will display an animated rotating 3D Mandelbrot set using matplotlib's interactive viewer.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## 📜 License

This project is open source and available for educational and research purposes.

## 🙏 Acknowledgments

- The mathematical beauty of Benoit Mandelbrot's discovery
- The Python scientific computing community
- Flask web framework developers
- Matplotlib visualization library

## 📚 Further Reading

- [Mandelbrot Set on Wikipedia](https://en.wikipedia.org/wiki/Mandelbrot_set)
- [Quaternion Fractals](https://en.wikipedia.org/wiki/Quaternion)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [NumPy Documentation](https://numpy.org/doc/)

---

**Made with ❤️ and mathematics**

Explore the infinite complexity at the boundary of order and chaos! 🌌
