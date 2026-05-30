import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk, ImageOps
import numpy as np
import os


class PixelRearrangerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pixel Rearranger Pro")
        self.root.resizable(False, False)

        # Load target image
        self.target_path = os.path.join(os.path.dirname(__file__), "target.JPG")
        self.target_img = Image.open(self.target_path)

        # Fix orientation based on EXIF data
        self.target_img = ImageOps.exif_transpose(self.target_img)

        # Get target dimensions for aspect ratio
        self.target_width, self.target_height = self.target_img.size
        self.aspect_ratio = self.target_width / self.target_height

        # Processing size - maintain aspect ratio, max 80px on longest side
        self.max_process_size = 80
        if self.target_width > self.target_height:
            self.process_width = self.max_process_size
            self.process_height = int(self.max_process_size / self.aspect_ratio)
        else:
            self.process_height = self.max_process_size
            self.process_width = int(self.max_process_size * self.aspect_ratio)
        self.process_size = (self.process_width, self.process_height)

        # Set moderate window size (max 600px on longest side)
        self.max_display_size = 600
        if self.target_width > self.target_height:
            self.display_width = self.max_display_size
            self.display_height = int(self.max_display_size / self.aspect_ratio)
        else:
            self.display_height = self.max_display_size
            self.display_width = int(self.max_display_size * self.aspect_ratio)

        # State
        self.source_img = None
        self.source_array = None
        self.target_array = None
        self.original_pixels = None  # Original positions
        self.target_pixels = None    # Target positions
        self.animating = False

        # Setup UI
        self.setup_ui()

    def setup_ui(self):
        # Configure window
        self.root.configure(bg="#1a1a1a")

        # Main container
        main_frame = tk.Frame(self.root, padx=30, pady=30, bg="#1a1a1a")
        main_frame.pack()

        # Title
        title_label = tk.Label(
            main_frame,
            text="Pixel Rearranger Pro",
            font=("Helvetica", 24, "bold"),
            bg="#1a1a1a",
            fg="#ffffff"
        )
        title_label.pack(pady=(0, 30))

        # Canvas container with border
        canvas_container = tk.Frame(
            main_frame,
            bg="#2a2a2a",
            padx=3,
            pady=3
        )
        canvas_container.pack()

        # Canvas for image display
        self.canvas = tk.Canvas(
            canvas_container,
            width=self.display_width,
            height=self.display_height,
            bg="#0a0a0a",
            highlightthickness=0
        )
        self.canvas.pack()

        # Buttons frame
        button_frame = tk.Frame(main_frame, bg="#1a1a1a")
        button_frame.pack(pady=30)

        # Upload button
        self.upload_btn = tk.Button(
            button_frame,
            text="📁 Upload Image",
            command=self.upload_image,
            font=("Helvetica", 11, "bold"),
            width=18,
            bg="#3b82f6",
            fg="white",
            activebackground="#2563eb",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=12
        )
        self.upload_btn.pack(side=tk.LEFT, padx=8)

        # Rearrange button (disabled initially)
        self.rearrange_btn = tk.Button(
            button_frame,
            text="✨ Rearrange",
            command=self.start_rearrangement,
            font=("Helvetica", 11, "bold"),
            width=18,
            bg="#10b981",
            fg="white",
            activebackground="#059669",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            state="disabled",
            padx=20,
            pady=12
        )
        self.rearrange_btn.pack(side=tk.LEFT, padx=8)

        # Reset button (hidden initially)
        self.reset_btn = tk.Button(
            button_frame,
            text="🔄 New Image",
            command=self.reset,
            font=("Helvetica", 11, "bold"),
            width=18,
            bg="#8b5cf6",
            fg="white",
            activebackground="#7c3aed",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=12
        )

        # Show placeholder text
        self.show_placeholder()

    def show_placeholder(self):
        self.canvas.delete("all")
        # Add instruction text
        self.canvas.create_text(
            self.display_width // 2,
            self.display_height // 2,
            text="Upload an image to begin",
            fill="#666666",
            font=("Helvetica", 14)
        )

    def upload_image(self):
        file_path = filedialog.askopenfilename(
            title="Select Source Image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.webp"),
                ("All files", "*.*")
            ]
        )

        if file_path:
            try:
                # Load and process source image
                self.source_img = Image.open(file_path).convert("RGB")

                # Calculate pixel rearrangement
                self.calculate_rearrangement()

                # Display source image
                self.display_image(self.source_img)

                # Enable rearrange button
                self.rearrange_btn.config(state="normal")

            except Exception as e:
                messagebox.showerror("Error", f"Failed to load image: {e}")

    def calculate_rearrangement(self):
        # Resize both images to processing size
        source_resized = self.source_img.resize(self.process_size)
        target_resized = self.target_img.resize(self.process_size)

        # Convert to numpy arrays
        self.source_array = np.array(source_resized)
        target_array = np.array(target_resized)

        height, width = self.source_array.shape[:2]

        # Flatten to pixel lists
        source_pixels = self.source_array.reshape(-1, 3)
        target_pixels = target_array.reshape(-1, 3)

        # Calculate brightness (luminance)
        def brightness(pixels):
            return 0.299 * pixels[:, 0] + 0.587 * pixels[:, 1] + 0.114 * pixels[:, 2]

        source_brightness = brightness(source_pixels)
        target_brightness = brightness(target_pixels)

        # Get sorted indices
        source_order = np.argsort(source_brightness)
        target_order = np.argsort(target_brightness)

        # Create mapping: for each target position, which source pixel goes there
        # We need to track original positions and target positions
        self.original_pixels = []
        self.target_pixels = []

        for i, target_idx in enumerate(target_order):
            source_idx = source_order[i]

            # Original position (x, y)
            orig_y, orig_x = divmod(source_idx, width)
            target_y, target_x = divmod(target_idx, width)

            # The pixel color (from source)
            pixel_color = tuple(source_pixels[source_idx])

            self.original_pixels.append({
                'color': pixel_color,
                'orig_x': orig_x,
                'orig_y': orig_y,
                'target_x': target_x,
                'target_y': target_y
            })

        # Also store for display
        self.target_array = target_array

    def display_image(self, img):
        # Resize for display
        display_img = img.resize((self.display_width, self.display_height), Image.Resampling.NEAREST)
        photo = ImageTk.PhotoImage(display_img)

        self.canvas.delete("all")
        self.canvas.create_image(
            self.display_width // 2,
            self.display_height // 2,
            image=photo,
            anchor="center"
        )
        self.canvas.image = photo  # Keep reference

    def start_rearrangement(self):
        if self.animating:
            return

        self.animating = True
        self.rearrange_btn.config(state="disabled")
        self.upload_btn.config(state="disabled")

        # Start animation
        self.animate_pixels()

    def animate_pixels(self):
        total_frames = 160

        height, width = self.source_array.shape[:2]

        # Create position arrays for interpolation (done once)
        orig_positions = np.array([[p['orig_y'], p['orig_x']] for p in self.original_pixels], dtype=np.float64)
        target_positions = np.array([[p['target_y'], p['target_x']] for p in self.original_pixels], dtype=np.float64)
        colors = np.array([p['color'] for p in self.original_pixels])

        def ease_in_out_quad(t):
            """Smooth easing with more visible movement at the end"""
            if t < 0.5:
                return 2 * t * t
            else:
                return 1 - pow(-2 * t + 2, 2) / 2

        # Pre-calculate eased progress values
        progress_values = [ease_in_out_quad(i / total_frames) for i in range(total_frames + 1)]

        # Animation state
        self.current_frame = 0

        def render_and_show_frame(frame_num):
            # Get eased progress for this frame
            eased_progress = progress_values[frame_num]

            # Interpolate positions (keep as float until final)
            current_positions = orig_positions + (target_positions - orig_positions) * eased_progress

            # Create output array
            output_array = np.zeros((height, width, 3), dtype=np.uint8)

            # Only round to int at the very last frame
            if frame_num == total_frames:
                pos_y = target_positions[:, 0].astype(int)
                pos_x = target_positions[:, 1].astype(int)
            else:
                pos_y = np.round(current_positions[:, 0]).astype(int)
                pos_x = np.round(current_positions[:, 1]).astype(int)

            # Clip to valid range
            pos_y = np.clip(pos_y, 0, height - 1)
            pos_x = np.clip(pos_x, 0, width - 1)

            # Place pixels at their interpolated positions
            output_array[pos_y, pos_x] = colors

            # Convert to PIL Image and display
            img = Image.fromarray(output_array)
            display_img = img.resize((self.display_width, self.display_height), Image.Resampling.NEAREST)
            photo = ImageTk.PhotoImage(display_img)

            self.canvas.delete("all")
            self.canvas.create_image(
                self.display_width // 2,
                self.display_height // 2,
                image=photo,
                anchor="center"
            )
            self.canvas.image = photo

            # Schedule next frame OR complete
            if frame_num < total_frames:
                self.current_frame = frame_num + 1
                self.root.after(70, render_and_show_frame, self.current_frame)
            else:
                # Animation done - ALL pixels now at final positions
                self.animation_complete()

        # Start animation
        render_and_show_frame(0)

    def animation_complete(self):
        self.animating = False

        # Show reset button
        self.reset_btn.pack(side=tk.LEFT, padx=5)
        self.rearrange_btn.config(state="disabled")

    def reset(self):
        # Clear state
        self.source_img = None
        self.source_array = None
        self.original_pixels = None
        self.target_pixels = None

        # Reset buttons
        self.upload_btn.config(state="normal")
        self.rearrange_btn.config(state="disabled")
        self.reset_btn.pack_forget()

        # Show placeholder
        self.show_placeholder()


def main():
    root = tk.Tk()
    app = PixelRearrangerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
