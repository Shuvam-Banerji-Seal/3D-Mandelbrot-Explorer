"""
Enhanced Mandelbrot Set Rendering Engine
Supports both 3D and 4D (quaternion) Mandelbrot sets
Uses NumPy for efficient computation and Matplotlib for visualization
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from mpl_toolkits.mplot3d import Axes3D
import io
from PIL import Image


def compute_mandelbrot_3d(width=400, height=400, max_iter=100, zoom=1.0, center_x=0.0, center_y=0.0):
    """
    Compute the traditional Mandelbrot set for 3D visualization
    
    Args:
        width: Resolution width
        height: Resolution height
        max_iter: Maximum iterations before considering a point in the set
        zoom: Zoom level (higher = more zoomed in)
        center_x: X coordinate of the center point
        center_y: Y coordinate of the center point
        
    Returns:
        2D numpy array with iteration counts
    """
    # Define the complex plane boundaries
    scale = 2.0 / zoom
    x_min, x_max = center_x - scale, center_x + scale
    y_min, y_max = center_y - scale, center_y + scale
    
    # Create coordinate arrays
    x = np.linspace(x_min, x_max, width)
    y = np.linspace(y_min, y_max, height)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    
    # Initialize arrays
    Z = np.zeros_like(C)
    M = np.zeros(C.shape)
    
    # Iterate the Mandelbrot formula: z = z^2 + c
    for i in range(max_iter):
        # Calculate which points haven't escaped
        mask = np.abs(Z) <= 2
        
        # Update Z for points that haven't escaped
        Z[mask] = Z[mask]**2 + C[mask]
        
        # Record the iteration count for points that just escaped
        M[mask] = i
    
    # Smooth the iteration count for better visualization
    # This applies a continuous coloring technique using logarithmic smoothing
    # to eliminate banding artifacts in the fractal boundary visualization
    M = M + 1 - np.log(np.log(np.abs(Z) + 1)) / np.log(2)
    M = np.nan_to_num(M, nan=0.0, posinf=max_iter, neginf=0.0)
    
    return M


def compute_mandelbrot_4d(width=400, height=400, max_iter=100, zoom=1.0, center_x=0.0, center_y=0.0):
    """
    Compute a 4D Mandelbrot set using quaternions
    This creates a slice through 4D space for visualization
    
    Args:
        width: Resolution width
        height: Resolution height  
        max_iter: Maximum iterations
        zoom: Zoom level
        center_x: X coordinate of center
        center_y: Y coordinate of center
        
    Returns:
        2D numpy array with iteration counts
    """
    scale = 2.0 / zoom
    x_min, x_max = center_x - scale, center_x + scale
    y_min, y_max = center_y - scale, center_y + scale
    
    x = np.linspace(x_min, x_max, width)
    y = np.linspace(y_min, y_max, height)
    
    M = np.zeros((height, width))
    
    # Quaternion Mandelbrot: iterate q = q^2 + c
    # where q = (a, b, c, d) in quaternion space
    # We'll use a slice where c=0, d=0 for visualization
    for i in range(height):
        for j in range(width):
            # Quaternion components
            qa, qb, qc, qd = x[j], y[i], 0.0, 0.0
            ca, cb, cc, cd = x[j], y[i], 0.0, 0.0
            
            iteration = 0
            while iteration < max_iter:
                # Quaternion magnitude squared
                mag_sq = qa*qa + qb*qb + qc*qc + qd*qd
                
                if mag_sq > 4.0:
                    break
                
                # Quaternion multiplication: q = q^2 + c
                new_qa = qa*qa - qb*qb - qc*qc - qd*qd + ca
                new_qb = 2*qa*qb + cb
                new_qc = 2*qa*qc + cc
                new_qd = 2*qa*qd + cd
                
                qa, qb, qc, qd = new_qa, new_qb, new_qc, new_qd
                iteration += 1
            
            # Apply smooth coloring
            if iteration < max_iter:
                mag = np.sqrt(mag_sq)
                M[i, j] = iteration + 1 - np.log(np.log(mag + 1)) / np.log(2)
            else:
                M[i, j] = max_iter
    
    M = np.nan_to_num(M, nan=0.0, posinf=max_iter, neginf=0.0)
    return M


def create_3d_visualization(mandelbrot_data, colormap='viridis', rotation=45, elevation=30, max_iter=100):
    """
    Create a 3D visualization of the Mandelbrot set
    
    Args:
        mandelbrot_data: 2D array of iteration counts
        colormap: Matplotlib colormap name
        rotation: Azimuthal viewing angle (degrees)
        elevation: Elevation viewing angle (degrees)
        max_iter: Maximum iterations (for z-axis scaling)
        
    Returns:
        BytesIO buffer containing PNG image
    """
    height, width = mandelbrot_data.shape
    
    # Create coordinate grids
    x = np.linspace(-2, 2, width)
    y = np.linspace(-2, 2, height)
    X, Y = np.meshgrid(x, y)
    
    # Create figure
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # Create surface plot
    surf = ax.plot_surface(X, Y, mandelbrot_data, cmap=colormap,
                           linewidth=0, antialiased=True, alpha=0.9)
    
    # Set viewing angle
    ax.view_init(elev=elevation, azim=rotation)
    
    # Customize axes
    ax.set_xlabel('Real axis', fontsize=10)
    ax.set_ylabel('Imaginary axis', fontsize=10)
    ax.set_zlabel('Iterations', fontsize=10)
    ax.set_title('3D Mandelbrot Set', fontsize=14, fontweight='bold')
    ax.set_zlim(0, max_iter)
    
    # Add colorbar
    fig.colorbar(surf, ax=ax, shrink=0.5, aspect=5)
    
    # Save to buffer
    buf = io.BytesIO()
    plt.tight_layout()
    plt.savefig(buf, format='png', dpi=100, bbox_inches='tight')
    plt.close(fig)
    buf.seek(0)
    
    return buf


def create_4d_visualization(mandelbrot_data, colormap='plasma', rotation=45, elevation=30, max_iter=100):
    """
    Create a 3D visualization of the 4D Mandelbrot set slice
    
    Args:
        mandelbrot_data: 2D array of iteration counts from 4D computation
        colormap: Matplotlib colormap name
        rotation: Azimuthal viewing angle (degrees)
        elevation: Elevation viewing angle (degrees)
        max_iter: Maximum iterations (for z-axis scaling)
        
    Returns:
        BytesIO buffer containing PNG image
    """
    height, width = mandelbrot_data.shape
    
    # Create coordinate grids
    x = np.linspace(-2, 2, width)
    y = np.linspace(-2, 2, height)
    X, Y = np.meshgrid(x, y)
    
    # Create figure
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # Create surface plot with different style for 4D
    surf = ax.plot_surface(X, Y, mandelbrot_data, cmap=colormap,
                           linewidth=0, antialiased=True, alpha=0.85,
                           vmin=0, vmax=max_iter)
    
    # Set viewing angle
    ax.view_init(elev=elevation, azim=rotation)
    
    # Customize axes
    ax.set_xlabel('Re(q)', fontsize=10)
    ax.set_ylabel('Im(q)', fontsize=10)
    ax.set_zlabel('Iterations', fontsize=10)
    ax.set_title('4D Mandelbrot Set (Quaternion Slice)', fontsize=14, fontweight='bold')
    ax.set_zlim(0, max_iter)
    
    # Add colorbar
    fig.colorbar(surf, ax=ax, shrink=0.5, aspect=5)
    
    # Add watermark/label
    fig.text(0.99, 0.01, '4D Quaternion Mandelbrot', 
             ha='right', va='bottom', fontsize=8, alpha=0.5)
    
    # Save to buffer
    buf = io.BytesIO()
    plt.tight_layout()
    plt.savefig(buf, format='png', dpi=100, bbox_inches='tight')
    plt.close(fig)
    buf.seek(0)
    
    return buf


def create_animated_rotation(render_type='3d', width=300, height=300, max_iter=80, 
                            frames=36, zoom=1.0, colormap='viridis'):
    """
    Create an animated GIF of rotating Mandelbrot set
    
    Args:
        render_type: '3d' or '4d'
        width: Resolution width
        height: Resolution height
        max_iter: Maximum iterations
        frames: Number of frames in animation
        zoom: Zoom level
        colormap: Matplotlib colormap
        
    Returns:
        BytesIO buffer containing animated GIF
    """
    # Compute the Mandelbrot data once
    if render_type == '3d':
        mandelbrot_data = compute_mandelbrot_3d(width, height, max_iter, zoom, 0.0, 0.0)
    else:
        mandelbrot_data = compute_mandelbrot_4d(width, height, max_iter, zoom, 0.0, 0.0)
    
    # Create coordinate grids
    x = np.linspace(-2, 2, width)
    y = np.linspace(-2, 2, height)
    X, Y = np.meshgrid(x, y)
    
    # Generate frames
    images = []
    for frame in range(frames):
        angle = frame * (360 / frames)
        
        fig = plt.figure(figsize=(6, 5))
        ax = fig.add_subplot(111, projection='3d')
        
        # Plot surface
        ax.plot_surface(X, Y, mandelbrot_data, cmap=colormap,
                       linewidth=0, antialiased=True, alpha=0.9)
        
        ax.view_init(elev=30, azim=angle)
        ax.set_zlim(0, max_iter)
        
        title = f'{"4D " if render_type == "4d" else "3D "}Mandelbrot Set'
        ax.set_title(f'{title} (Frame {frame+1}/{frames})', fontsize=10)
        ax.set_xlabel('Re', fontsize=8)
        ax.set_ylabel('Im', fontsize=8)
        ax.set_zlabel('Iter', fontsize=8)
        
        # Save frame to buffer
        buf = io.BytesIO()
        plt.tight_layout()
        plt.savefig(buf, format='png', dpi=60, bbox_inches='tight')
        plt.close(fig)
        buf.seek(0)
        
        # Convert to PIL Image
        img = Image.open(buf)
        images.append(img)
    
    # Save as animated GIF
    gif_buffer = io.BytesIO()
    images[0].save(
        gif_buffer,
        format='GIF',
        save_all=True,
        append_images=images[1:],
        duration=100,  # 100ms per frame
        loop=0
    )
    gif_buffer.seek(0)
    
    return gif_buffer
