"""
3D/4D Mandelbrot Explorer - Flask Web Application
A modern web interface for exploring the Mandelbrot set in 3D and 4D
"""

import matplotlib
matplotlib.use('Agg')  # Use non-GUI backend before other matplotlib imports

from flask import Flask, render_template, request, jsonify, send_file
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from mpl_toolkits.mplot3d import Axes3D
import io
import base64
from PIL import Image
import os
from datetime import datetime

from mandelbrot_engine import (
    compute_mandelbrot_3d,
    compute_mandelbrot_4d,
    create_3d_visualization,
    create_4d_visualization,
    create_animated_rotation
)

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Ensure renders directory exists
os.makedirs('static/renders', exist_ok=True)


@app.route('/')
def index():
    """Main page with visualization controls"""
    return render_template('index.html')


@app.route('/api/render', methods=['POST'])
def render_mandelbrot():
    """
    Render Mandelbrot set based on parameters
    Returns: JSON with image data and metadata
    """
    try:
        data = request.json
        
        # Extract parameters with defaults
        render_type = data.get('type', '3d')
        width = int(data.get('width', 400))
        height = int(data.get('height', 400))
        max_iterations = int(data.get('max_iterations', 100))
        zoom = float(data.get('zoom', 1.0))
        center_x = float(data.get('center_x', 0.0))
        center_y = float(data.get('center_y', 0.0))
        colormap = data.get('colormap', 'viridis')
        rotation_angle = float(data.get('rotation_angle', 45))
        elevation = float(data.get('elevation', 30))
        
        # Compute Mandelbrot set
        if render_type == '3d':
            mandelbrot_data = compute_mandelbrot_3d(
                width, height, max_iterations, zoom, center_x, center_y
            )
            img_buffer = create_3d_visualization(
                mandelbrot_data, colormap, rotation_angle, elevation, max_iterations
            )
        elif render_type == '4d':
            mandelbrot_data = compute_mandelbrot_4d(
                width, height, max_iterations, zoom, center_x, center_y
            )
            img_buffer = create_4d_visualization(
                mandelbrot_data, colormap, rotation_angle, elevation, max_iterations
            )
        else:
            return jsonify({'error': 'Invalid render type'}), 400
        
        # Convert to base64 for JSON response
        img_buffer.seek(0)
        img_base64 = base64.b64encode(img_buffer.read()).decode('utf-8')
        
        return jsonify({
            'success': True,
            'image': f'data:image/png;base64,{img_base64}',
            'metadata': {
                'type': render_type,
                'width': width,
                'height': height,
                'max_iterations': max_iterations,
                'zoom': zoom,
                'center': [center_x, center_y],
                'timestamp': datetime.now().isoformat()
            }
        })
        
    except Exception as e:
        # Log the error for debugging but don't expose stack traces to users
        app.logger.error(f'Render error: {str(e)}', exc_info=True)
        return jsonify({'success': False, 'error': 'An error occurred during rendering. Please try again.'}), 500


@app.route('/api/animate', methods=['POST'])
def animate_mandelbrot():
    """
    Create an animated rotation of the Mandelbrot set
    Returns: JSON with animated GIF data
    """
    try:
        data = request.json
        
        render_type = data.get('type', '3d')
        width = int(data.get('width', 300))
        height = int(data.get('height', 300))
        max_iterations = int(data.get('max_iterations', 80))
        frames = int(data.get('frames', 36))
        zoom = float(data.get('zoom', 1.0))
        colormap = data.get('colormap', 'viridis')
        
        # Generate animation
        gif_buffer = create_animated_rotation(
            render_type, width, height, max_iterations, frames, zoom, colormap
        )
        
        # Convert to base64
        gif_buffer.seek(0)
        gif_base64 = base64.b64encode(gif_buffer.read()).decode('utf-8')
        
        return jsonify({
            'success': True,
            'animation': f'data:image/gif;base64,{gif_base64}',
            'metadata': {
                'type': render_type,
                'frames': frames,
                'timestamp': datetime.now().isoformat()
            }
        })
        
    except Exception as e:
        # Log the error for debugging but don't expose stack traces to users
        app.logger.error(f'Animation error: {str(e)}', exc_info=True)
        return jsonify({'success': False, 'error': 'An error occurred during animation generation. Please try again.'}), 500


@app.route('/api/download/<render_type>')
def download_render(render_type):
    """Download the current render as a file"""
    # This would save and return the last rendered image
    # For now, we'll generate a simple example
    return jsonify({'message': 'Download feature - use Save Image button in browser'})


@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'version': '2.0.0'})


def main():
    """Main entry point for the application"""
    import os
    
    print("=" * 60)
    print("3D/4D Mandelbrot Explorer - Web Interface")
    print("=" * 60)
    print("\nStarting Flask server...")
    print("Open your browser and navigate to: http://localhost:5000")
    print("\nPress CTRL+C to stop the server")
    print("=" * 60)
    
    # Use debug mode only in development, not in production
    debug_mode = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    
    app.run(host='0.0.0.0', port=5000, debug=debug_mode)


if __name__ == '__main__':
    main()
