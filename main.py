import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
import base64
import time
from PIL import Image, ImageTk, ImageDraw
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import threading

class AESAdvancedSuite:
    def __init__(self, root):
        self.root = root
        self.root.title("🔷 AES ADVANCED ENCRYPTION SUITE | NIST STANDARDS 🔷")
        self.root.geometry("1600x1000")
        self.root.configure(bg='#0a0e27')  # Deep modern purple-blue
        
        # Modern gradient colors
        self.bg_color = "#0a0e27"
        self.primary = "#5e3c99"  # Deep purple
        self.secondary = "#00b4d8"  # Teal
        self.accent = "#ff006e"  # Neon pink
        self.success = "#00f5d4"
        
        self.setup_ui()
        self.image_data = None
        self.encrypted_blocks = []
        
    def setup_ui(self):
        main_container = tk.Frame(self.root, bg=self.bg_color)
        main_container.pack(fill=tk.BOTH, expand=True)
        
        self.create_modern_header(main_container)
        
        # Notebook
        style = ttk.Style()
        style.theme_use('default')
        style.configure('AES.TNotebook', background=self.bg_color, borderwidth=0)
        style.configure('AES.TNotebook.Tab', background='#1a1f3a', foreground=self.secondary,
                       padding=[15, 8], font=('Segoe UI', 10, 'bold'))
        style.map('AES.TNotebook.Tab',
                 background=[('selected', self.primary), ('active', '#2a2f4a')],
                 foreground=[('selected', 'white'), ('active', self.secondary)])
        
        notebook = ttk.Notebook(main_container, style='AES.TNotebook')
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Tabs
        self.tab1 = tk.Frame(notebook, bg=self.bg_color)
        notebook.add(self.tab1, text="🎨 AES MODES COMPARISON")
        self.setup_aes_modes()
        
        self.tab2 = tk.Frame(notebook, bg=self.bg_color)
        notebook.add(self.tab2, text="🔬 AVALANCHE EFFECT (CBC)")
        self.setup_avalanche()
        
        self.tab3 = tk.Frame(notebook, bg=self.bg_color)
        notebook.add(self.tab3, text="⚠️ NONCE-REUSE VULNERABILITY")
        self.setup_nonce_reuse()
        
        self.tab4 = tk.Frame(notebook, bg=self.bg_color)
        notebook.add(self.tab4, text="⚡ PERFORMANCE COMPARISON")
        self.setup_performance()
        
        self.create_status_bar(main_container)
    
    def create_modern_header(self, parent):
        header = tk.Frame(parent, bg=self.bg_color, height=80)
        header.pack(fill=tk.X, pady=(10, 0))
        
        header_text = """
╔══════════════════════════════════════════════════════════════════════════════════════════════╗
║   █████╗ ███████╗███████╗    ██████╗ ██╗   ██╗██╗████████╗███████╗                         ║
║  ██╔══██╗██╔════╝██╔════╝    ██╔══██╗╚██╗ ██╔╝██║╚══██╔══╝██╔════╝                         ║
║  ███████║█████╗  ███████╗    ██████╔╝ ╚████╔╝ ██║   ██║   █████╗                           ║
║  ██╔══██║██╔══╝  ╚════██║    ██╔══██╗  ╚██╔╝  ██║   ██║   ██╔══╝                           ║
║  ██║  ██║███████╗███████║    ██████╔╝   ██║   ██║   ██║   ███████╗                         ║
║  ╚═╝  ╚═╝╚══════╝╚══════╝    ╚═════╝    ╚═╝   ╚═╝   ╚═╝   ╚══════╝                         ║
║                    ADVANCED ENCRYPTION STANDARD - NIST APPROVED                           ║
╚══════════════════════════════════════════════════════════════════════════════════════════════╝
"""
        lbl = tk.Label(header, text=header_text, font=('Courier', 7), fg=self.secondary,
                      bg=self.bg_color, justify=tk.LEFT)
        lbl.pack()
    
    def create_status_bar(self, parent):
        status_frame = tk.Frame(parent, bg='#1a1f3a', height=30)
        status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        self.status_label = tk.Label(status_frame, text="🔷 AES ENGINE READY | NIST COMPLIANT",
                                     font=('Segoe UI', 9), fg=self.success, bg='#1a1f3a')
        self.status_label.pack(side=tk.LEFT, padx=10)
        
        for _ in range(3):
            sym = tk.Label(status_frame, text="◆", font=('Arial', 10), fg=self.primary, bg='#1a1f3a')
            sym.pack(side=tk.RIGHT, padx=5)
    
    # ==================== AES CORE FUNCTIONS ====================
    def aes_ecb_encrypt(self, data, key):
        """AES-ECB encryption"""
        cipher = AES.new(key, AES.MODE_ECB)
        padded = pad(data, AES.block_size)
        return cipher.encrypt(padded)
    
    def aes_cbc_encrypt(self, data, key, iv=None):
        """AES-CBC encryption with random IV"""
        if iv is None:
            iv = get_random_bytes(AES.block_size)
        cipher = AES.new(key, AES.MODE_CBC, iv)
        padded = pad(data, AES.block_size)
        ciphertext = cipher.encrypt(padded)
        return iv + ciphertext
    
    def aes_ctr_encrypt(self, data, key, nonce=None):
        """AES-CTR encryption"""
        if nonce is None:
            nonce = get_random_bytes(8)
        cipher = AES.new(key, AES.MODE_CTR, nonce=nonce)
        ciphertext = cipher.encrypt(data)
        return nonce + ciphertext
    
    # ==================== TAB 1: AES MODES COMPARISON ====================
    def setup_aes_modes(self):
        main_frame = tk.Frame(self.tab1, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Control panel
        control_frame = tk.Frame(main_frame, bg=self.bg_color)
        control_frame.pack(fill=tk.X, pady=10)
        
        tk.Button(control_frame, text="🎨 Generate Test Image", command=self.generate_test_image,
                 font=('Segoe UI', 10, 'bold'), bg=self.primary, fg='white', padx=15).pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_frame, text="🔒 AES-128-ECB", command=self.encrypt_image_ecb,
                 font=('Segoe UI', 10, 'bold'), bg=self.accent, fg='white', padx=15).pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_frame, text="🔒 AES-256-CBC", command=self.encrypt_image_cbc,
                 font=('Segoe UI', 10, 'bold'), bg=self.primary, fg='white', padx=15).pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_frame, text="🔒 AES-256-CTR", command=self.encrypt_image_ctr,
                 font=('Segoe UI', 10, 'bold'), bg=self.secondary, fg='white', padx=15).pack(side=tk.LEFT, padx=5)
        
        # Image display
        image_frame = tk.Frame(main_frame, bg=self.bg_color)
        image_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Original
        orig_frame = tk.LabelFrame(image_frame, text="ORIGINAL IMAGE", 
                                   font=('Segoe UI', 9, 'bold'),
                                   fg=self.success, bg=self.bg_color, relief=tk.GROOVE, bd=2)
        orig_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        self.original_canvas = tk.Canvas(orig_frame, width=200, height=200, bg='black')
        self.original_canvas.pack(pady=10)
        
        # ECB
        ecb_frame = tk.LabelFrame(image_frame, text="AES-128-ECB", 
                                  font=('Segoe UI', 9, 'bold'),
                                  fg=self.accent, bg=self.bg_color, relief=tk.GROOVE, bd=2)
        ecb_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        self.ecb_canvas = tk.Canvas(ecb_frame, width=200, height=200, bg='black')
        self.ecb_canvas.pack(pady=10)
        
        # CBC
        cbc_frame = tk.LabelFrame(image_frame, text="AES-256-CBC", 
                                  font=('Segoe UI', 9, 'bold'),
                                  fg=self.primary, bg=self.bg_color, relief=tk.GROOVE, bd=2)
        cbc_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        self.cbc_canvas = tk.Canvas(cbc_frame, width=200, height=200, bg='black')
        self.cbc_canvas.pack(pady=10)
        
        # CTR
        ctr_frame = tk.LabelFrame(image_frame, text="AES-256-CTR", 
                                  font=('Segoe UI', 9, 'bold'),
                                  fg=self.secondary, bg=self.bg_color, relief=tk.GROOVE, bd=2)
        ctr_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        self.ctr_canvas = tk.Canvas(ctr_frame, width=200, height=200, bg='black')
        self.ctr_canvas.pack(pady=10)
        
        # Comments
        comment_frame = tk.LabelFrame(main_frame, text="ANALYSIS", 
                                      font=('Segoe UI', 9, 'bold'),
                                      fg=self.secondary, bg=self.bg_color, relief=tk.GROOVE, bd=2)
        comment_frame.pack(fill=tk.X, pady=10)
        
        self.comment_text = scrolledtext.ScrolledText(comment_frame, height=6, font=('Consolas', 10),
                                                      bg='#1a1f3a', fg='#00ff00')
        self.comment_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def generate_test_image(self):
        """Generate a 64x64 test pattern with visible structure"""
        size = 128
        img_array = np.zeros((size, size, 3), dtype=np.uint8)
        
        # Create pattern with clear structure
        for i in range(size):
            for j in range(size):
                # Red channel - horizontal stripes
                if i < size//2:
                    img_array[i, j, 0] = 255 if (i // 8) % 2 == 0 else 0
                else:
                    img_array[i, j, 0] = (i * j) % 256
                
                # Green channel - vertical stripes
                if j < size//2:
                    img_array[i, j, 1] = 255 if (j // 8) % 2 == 0 else 0
                else:
                    img_array[i, j, 1] = (i * j * 2) % 256
                
                # Blue channel - checkerboard
                img_array[i, j, 2] = 255 if ((i // 8) + (j // 8)) % 2 == 0 else 0
        
        self.image_data = img_array
        
        # Display
        img = Image.fromarray(img_array, 'RGB')
        img = img.resize((200, 200), Image.NEAREST)
        self.original_photo = ImageTk.PhotoImage(img)
        self.original_canvas.create_image(100, 100, image=self.original_photo)
        
        self.status_label.config(text="🎨 Test pattern generated - Visible structure will reveal ECB weakness")
        self.comment_text.delete('1.0', tk.END)
        self.comment_text.insert('1.0', "Test image generated. Notice the clear patterns (stripes, checkerboard).\n")
        self.comment_text.insert(tk.END, "ECB mode will preserve these patterns, while CBC and CTR will randomize them.\n")
    
    def encrypt_image_ecb(self):
        if self.image_data is None:
            messagebox.showerror("Error", "Generate test image first!")
            return
        
        # Convert image to bytes
        flat_data = self.image_data.tobytes()
        
        # AES-128 key
        key = b'1234567890123456'  # 16 bytes for AES-128
        
        # Encrypt with ECB
        cipher = AES.new(key, AES.MODE_ECB)
        padded = pad(flat_data, AES.block_size)
        encrypted = cipher.encrypt(padded)
        
        # Convert back to image (first 128x128x3 bytes)
        encrypted_array = np.frombuffer(encrypted[:49152], dtype=np.uint8).reshape(128, 128, 3)
        
        # Display
        img = Image.fromarray(encrypted_array, 'RGB')
        img = img.resize((200, 200), Image.NEAREST)
        self.ecb_photo = ImageTk.PhotoImage(img)
        self.ecb_canvas.create_image(100, 100, image=self.ecb_photo)
        
        self.comment_text.insert(tk.END, "\n⚠️ ECB MODE: Patterns are still visible!\n")
        self.comment_text.insert(tk.END, "   Identical blocks encrypt to identical ciphertext blocks.\n")
        self.comment_text.insert(tk.END, "   This reveals structural information about the plaintext.\n")
        
        self.status_label.config(text="🔒 AES-128-ECB - Patterns preserved! Security risk demonstrated")
    
    def encrypt_image_cbc(self):
        if self.image_data is None:
            messagebox.showerror("Error", "Generate test image first!")
            return
        
        flat_data = self.image_data.tobytes()
        key = b'12345678901234567890123456789012'  # 32 bytes for AES-256
        iv = get_random_bytes(AES.block_size)
        
        cipher = AES.new(key, AES.MODE_CBC, iv)
        padded = pad(flat_data, AES.block_size)
        encrypted = cipher.encrypt(padded)
        
        encrypted_array = np.frombuffer(encrypted[:49152], dtype=np.uint8).reshape(128, 128, 3)
        
        img = Image.fromarray(encrypted_array, 'RGB')
        img = img.resize((200, 200), Image.NEAREST)
        self.cbc_photo = ImageTk.PhotoImage(img)
        self.cbc_canvas.create_image(100, 100, image=self.cbc_photo)
        
        self.comment_text.insert(tk.END, "\n✅ CBC MODE: Patterns completely randomized!\n")
        self.comment_text.insert(tk.END, "   Each block depends on previous block + random IV.\n")
        self.comment_text.insert(tk.END, "   No structural information leaks.\n")
        
        self.status_label.config(text="🔒 AES-256-CBC - Patterns randomized | Semantic security achieved")
    
    def encrypt_image_ctr(self):
        if self.image_data is None:
            messagebox.showerror("Error", "Generate test image first!")
            return
        
        flat_data = self.image_data.tobytes()
        key = b'12345678901234567890123456789012'  # 32 bytes for AES-256
        nonce = get_random_bytes(8)
        
        cipher = AES.new(key, AES.MODE_CTR, nonce=nonce)
        encrypted = cipher.encrypt(flat_data)
        
        encrypted_array = np.frombuffer(encrypted[:49152], dtype=np.uint8).reshape(128, 128, 3)
        
        img = Image.fromarray(encrypted_array, 'RGB')
        img = img.resize((200, 200), Image.NEAREST)
        self.ctr_photo = ImageTk.PhotoImage(img)
        self.ctr_canvas.create_image(100, 100, image=self.ctr_photo)
        
        self.comment_text.insert(tk.END, "\n✅ CTR MODE: Stream cipher mode - patterns randomized!\n")
        self.comment_text.insert(tk.END, "   Converts block cipher to stream cipher.\n")
        self.comment_text.insert(tk.END, "   No padding needed, parallelizable.\n")
        
        self.status_label.config(text="🔒 AES-256-CTR - Stream cipher mode | No patterns visible")
    
    # ==================== TAB 2: AVALANCHE EFFECT ====================
    def setup_avalanche(self):
        main_frame = tk.Frame(self.tab2, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Control
        control_frame = tk.Frame(main_frame, bg=self.bg_color)
        control_frame.pack(fill=tk.X, pady=10)
        
        tk.Button(control_frame, text="🔬 Test Avalanche Effect (1-bit IV Change)", 
                 command=self.test_avalanche,
                 font=('Segoe UI', 10, 'bold'), bg=self.secondary, fg='white', padx=15).pack()
        
        # Results
        results_frame = tk.Frame(main_frame, bg=self.bg_color)
        results_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Graph
        graph_frame = tk.LabelFrame(results_frame, text="BLOCK-BY-BLOCK BIT DIFFERENCES", 
                                    font=('Segoe UI', 9, 'bold'),
                                    fg=self.success, bg=self.bg_color, relief=tk.GROOVE, bd=2)
        graph_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.graph_canvas = tk.Frame(graph_frame, bg=self.bg_color)
        self.graph_canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Analysis
        analysis_frame = tk.LabelFrame(results_frame, text="AVALANCHE ANALYSIS", 
                                       font=('Segoe UI', 9, 'bold'),
                                       fg=self.accent, bg=self.bg_color, relief=tk.GROOVE, bd=2)
        analysis_frame.pack(fill=tk.X, pady=10)
        
        self.avalanche_text = scrolledtext.ScrolledText(analysis_frame, height=8, font=('Consolas', 10),
                                                        bg='#1a1f3a', fg='#00ff00')
        self.avalanche_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def test_avalanche(self):
        """Test avalanche effect by changing 1 bit in IV"""
        test_data = b"This is a test message for AES avalanche effect demonstration!" * 10
        key = b'12345678901234567890123456789012'  # AES-256
        
        # Original IV
        iv1 = b'\x00' * 16
        
        # Modified IV (flip first bit)
        iv2 = bytearray(iv1)
        iv2[0] = iv2[0] ^ 0x01
        iv2 = bytes(iv2)
        
        # Encrypt with both IVs
        cipher1 = AES.new(key, AES.MODE_CBC, iv1)
        cipher2 = AES.new(key, AES.MODE_CBC, iv2)
        
        padded = pad(test_data, AES.block_size)
        ct1 = cipher1.encrypt(padded)
        ct2 = cipher2.encrypt(padded)
        
        # Calculate bit differences per block
        block_size = AES.block_size
        num_blocks = len(ct1) // block_size
        differences = []
        
        for block_idx in range(num_blocks):
            start = block_idx * block_size
            end = start + block_size
            block1 = ct1[start:end]
            block2 = ct2[start:end]
            
            # Count differing bits
            diff_bits = sum(bin(b1 ^ b2).count('1') for b1, b2 in zip(block1, block2))
            differences.append(diff_bits)
        
        # Create graph
        for widget in self.graph_canvas.winfo_children():
            widget.destroy()
        
        fig, ax = plt.subplots(figsize=(10, 4))
        fig.patch.set_facecolor('#0a0e27')
        ax.set_facecolor('#1a1f3a')
        
        blocks = range(1, num_blocks + 1)
        ax.bar(blocks, differences, color='#ff006e', alpha=0.7, edgecolor='#00b4d8')
        ax.axhline(y=64, color='#00f5d4', linestyle='--', label='Expected (50% bits)')
        ax.set_xlabel('Block Number', color='#00b4d8')
        ax.set_ylabel('Different Bits', color='#00b4d8')
        ax.set_title('Avalanche Effect: 1-bit IV Change Propagation', color='#ff006e', fontsize=12)
        ax.tick_params(colors='#00b4d8')
        ax.legend()
        
        canvas = FigureCanvasTkAgg(fig, self.graph_canvas)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Analysis text
        self.avalanche_text.delete('1.0', tk.END)
        self.avalanche_text.insert('1.0', "🔬 AVALANCHE EFFECT ANALYSIS\n")
        self.avalanche_text.insert(tk.END, "=" * 60 + "\n\n")
        self.avalanche_text.insert(tk.END, f"Total blocks: {num_blocks}\n")
        self.avalanche_text.insert(tk.END, f"Average bit difference: {np.mean(differences):.1f} / 128 bits ({np.mean(differences)/128*100:.1f}%)\n\n")
        
        self.avalanche_text.insert(tk.END, "📊 OBSERVATIONS:\n")
        self.avalanche_text.insert(tk.END, "• Block 1 (first block) shows ~50% difference due to IV change\n")
        self.avalanche_text.insert(tk.END, "• ALL subsequent blocks are also affected (error propagation)\n")
        self.avalanche_text.insert(tk.END, "• Each block maintains ~50% difference - perfect avalanche!\n\n")
        
        self.avalanche_text.insert(tk.END, "💡 CONCLUSION:\n")
        self.avalanche_text.insert(tk.END, "CBC mode propagates IV errors through ALL blocks.\n")
        self.avalanche_text.insert(tk.END, "This demonstrates strong diffusion property of AES.\n")
        
        self.status_label.config(text="🔬 Avalanche test complete | 1-bit change affects entire ciphertext")
    
    # ==================== TAB 3: NONCE-REUSE VULNERABILITY ====================
    def setup_nonce_reuse(self):
        main_frame = tk.Frame(self.tab3, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Description
        desc_frame = tk.LabelFrame(main_frame, text="⚠️ CTR MODE NONCE-REUSE VULNERABILITY", 
                                   font=('Segoe UI', 10, 'bold'),
                                   fg=self.accent, bg=self.bg_color, relief=tk.GROOVE, bd=2)
        desc_frame.pack(fill=tk.X, pady=10)
        
        desc_text = """CRITICAL: Reusing the same (key, nonce) pair in CTR mode destroys security!
        Attacker can XOR ciphertexts to get M1 ⊕ M2, revealing both messages."""
        
        desc_lbl = tk.Label(desc_frame, text=desc_text, font=('Consolas', 10),
                           fg='#ffff00', bg=self.bg_color, wraplength=1400, justify=tk.LEFT)
        desc_lbl.pack(padx=10, pady=10)
        
        # Messages
        msg_frame = tk.Frame(main_frame, bg=self.bg_color)
        msg_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Message 1
        msg1_frame = tk.LabelFrame(msg_frame, text="MESSAGE 1", 
                                   font=('Segoe UI', 9, 'bold'),
                                   fg=self.success, bg=self.bg_color, relief=tk.GROOVE, bd=2)
        msg1_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        self.msg1_input = scrolledtext.ScrolledText(msg1_frame, height=5, font=('Consolas', 10),
                                                    bg='#1a1f3a', fg='#00ff00')
        self.msg1_input.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.msg1_input.insert('1.0', "CONFIDENTIAL: Attack at dawn. Meet at location alpha.")
        
        # Message 2
        msg2_frame = tk.LabelFrame(msg_frame, text="MESSAGE 2", 
                                   font=('Segoe UI', 9, 'bold'),
                                   fg=self.success, bg=self.bg_color, relief=tk.GROOVE, bd=2)
        msg2_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        self.msg2_input = scrolledtext.ScrolledText(msg2_frame, height=5, font=('Consolas', 10),
                                                    bg='#1a1f3a', fg='#00ff00')
        self.msg2_input.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.msg2_input.insert('1.0', "SECRET: Retreat at dusk. Move to location beta.")
        
        # Attack button
        tk.Button(main_frame, text="⚠️ EXPLOIT NONCE-REUSE VULNERABILITY", 
                 command=self.exploit_nonce_reuse,
                 font=('Segoe UI', 11, 'bold'), bg=self.accent, fg='white', pady=5).pack(pady=10)
        
        # Results
        results_frame = tk.LabelFrame(main_frame, text="ATTACK RESULTS - XOR ANALYSIS", 
                                      font=('Segoe UI', 9, 'bold'),
                                      fg=self.accent, bg=self.bg_color, relief=tk.GROOVE, bd=2)
        results_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.nonce_results = scrolledtext.ScrolledText(results_frame, height=12, font=('Consolas', 10),
                                                       bg='#1a1f3a', fg='#ff6600')
        self.nonce_results.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def exploit_nonce_reuse(self):
        msg1 = self.msg1_input.get('1.0', tk.END).strip().encode('utf-8')
        msg2 = self.msg2_input.get('1.0', tk.END).strip().encode('utf-8')
        
        # Use same nonce for both encryptions
        key = b'12345678901234567890123456789012'  # AES-256
        nonce = b'\x00' * 8  # Fixed nonce (vulnerable!)
        
        # Encrypt both messages with SAME nonce
        cipher1 = AES.new(key, AES.MODE_CTR, nonce=nonce)
        cipher2 = AES.new(key, AES.MODE_CTR, nonce=nonce)
        
        ct1 = cipher1.encrypt(msg1)
        ct2 = cipher2.encrypt(msg2)
        
        # Calculate XOR of ciphertexts
        min_len = min(len(ct1), len(ct2))
        xor_result = bytes(ct1[i] ^ ct2[i] for i in range(min_len))
        
        # Calculate XOR of plaintexts (for verification)
        xor_plain = bytes(msg1[i] ^ msg2[i] for i in range(min_len))
        
        self.nonce_results.delete('1.0', tk.END)
        self.nonce_results.insert('1.0', "⚠️ NONCE-REUSE ATTACK SUCCESSFUL!\n")
        self.nonce_results.insert(tk.END, "=" * 70 + "\n\n")
        
        self.nonce_results.insert(tk.END, f"C1 ⊕ C2 = {xor_result.hex()[:100]}...\n\n")
        self.nonce_results.insert(tk.END, f"M1 ⊕ M2 = {xor_plain.hex()[:100]}...\n\n")
        self.nonce_results.insert(tk.END, f"MATCH: {xor_result == xor_plain}\n\n")
        
        self.nonce_results.insert(tk.END, "🔴 CRITICAL OBSERVATION:\n")
        self.nonce_results.insert(tk.END, "C1 ⊕ C2 = M1 ⊕ M2\n\n")
        
        self.nonce_results.insert(tk.END, "💡 ATTACKER CAN NOW:\n")
        self.nonce_results.insert(tk.END, "1. XOR the two ciphertexts\n")
        self.nonce_results.insert(tk.END, "2. Guess words in M1 to reveal M2\n")
        self.nonce_results.insert(tk.END, "3. Recover both plaintexts completely\n\n")
        
        # Attempt partial recovery
        self.nonce_results.insert(tk.END, "🔓 PARTIAL RECOVERY ATTEMPT:\n")
        self.nonce_results.insert(tk.END, "Guessing 'CONFIDENTIAL' in M1 reveals in M2:\n")
        
        guess = b'CONFIDENTIAL'
        if len(guess) <= min_len:
            recovered = bytes(xor_result[i] ^ guess[i] for i in range(len(guess)))
            self.nonce_results.insert(tk.END, f"→ {recovered}\n\n")
        
        self.nonce_results.insert(tk.END, "💀 CONCLUSION: NEVER reuse (key, nonce) pairs in CTR mode!\n")
        
        self.status_label.config(text="⚠️ Nonce-reuse attack demonstrated | CTR mode completely broken")
    
    # ==================== TAB 4: PERFORMANCE COMPARISON ====================
    def setup_performance(self):
        main_frame = tk.Frame(self.tab4, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Control
        control_frame = tk.Frame(main_frame, bg=self.bg_color)
        control_frame.pack(fill=tk.X, pady=10)
        
        tk.Button(control_frame, text="⚡ Benchmark AES-128/192/256 (10 MB)", 
                 command=self.run_aes_benchmark,
                 font=('Segoe UI', 11, 'bold'), bg=self.primary, fg='white', padx=15).pack()
        
        # Results
        results_frame = tk.Frame(main_frame, bg=self.bg_color)
        results_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Graph
        graph_frame = tk.LabelFrame(results_frame, text="PERFORMANCE COMPARISON", 
                                    font=('Segoe UI', 9, 'bold'),
                                    fg=self.success, bg=self.bg_color, relief=tk.GROOVE, bd=2)
        graph_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.perf_graph_canvas = tk.Frame(graph_frame, bg=self.bg_color)
        self.perf_graph_canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Detailed results
        detail_frame = tk.LabelFrame(results_frame, text="DETAILED METRICS", 
                                     font=('Segoe UI', 9, 'bold'),
                                     fg=self.secondary, bg=self.bg_color, relief=tk.GROOVE, bd=2)
        detail_frame.pack(fill=tk.X, pady=10)
        
        self.perf_text = scrolledtext.ScrolledText(detail_frame, height=10, font=('Consolas', 10),
                                                   bg='#1a1f3a', fg='#00ff00')
        self.perf_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def run_aes_benchmark(self):
        """Benchmark AES-128, AES-192, AES-256"""
        data_size = 10 * 1024 * 1024  # 10 MB
        test_data = b'X' * data_size
        
        keys = {
            'AES-128': b'1234567890123456',  # 16 bytes
            'AES-192': b'123456789012345678901234',  # 24 bytes
            'AES-256': b'12345678901234567890123456789012'  # 32 bytes
        }
        
        results = {}
        
        self.perf_text.delete('1.0', tk.END)
        self.perf_text.insert('1.0', "🏦 BENCHMARKING AES PERFORMANCE\n")
        self.perf_text.insert(tk.END, "=" * 60 + "\n")
        self.perf_text.insert(tk.END, f"Data size: {data_size / (1024*1024):.0f} MB\n\n")
        self.root.update()
        
        for algo, key in keys.items():
            # Benchmark encryption
            start = time.time()
            cipher = AES.new(key, AES.MODE_ECB)
            padded = pad(test_data, AES.block_size)
            ciphertext = cipher.encrypt(padded)
            encrypt_time = time.time() - start
            
            # Benchmark decryption
            start = time.time()
            cipher2 = AES.new(key, AES.MODE_ECB)
            decrypted = cipher2.decrypt(ciphertext)
            decrypt_time = time.time() - start
            
            throughput = data_size / encrypt_time / (1024 * 1024)  # MB/s
            
            results[algo] = {
                'encrypt': encrypt_time,
                'decrypt': decrypt_time,
                'throughput': throughput,
                'rounds': 10 if algo == 'AES-128' else 12 if algo == 'AES-192' else 14
            }
            
            self.perf_text.insert(tk.END, f"{algo} ({results[algo]['rounds']} rounds):\n")
            self.perf_text.insert(tk.END, f"  Encrypt: {encrypt_time:.3f}s\n")
            self.perf_text.insert(tk.END, f"  Decrypt: {decrypt_time:.3f}s\n")
            self.perf_text.insert(tk.END, f"  Throughput: {throughput:.2f} MB/s\n\n")
            self.root.update()
        
        # Create graph
        for widget in self.perf_graph_canvas.winfo_children():
            widget.destroy()
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        fig.patch.set_facecolor('#0a0e27')
        
        # Throughput graph
        algorithms = list(results.keys())
        throughputs = [results[a]['throughput'] for a in algorithms]
        rounds = [results[a]['rounds'] for a in algorithms]
        
        ax1.bar(algorithms, throughputs, color=['#5e3c99', '#00b4d8', '#ff006e'])
        ax1.set_ylabel('Throughput (MB/s)', color='#00b4d8')
        ax1.set_title('AES Performance Comparison', color='#ff006e', fontsize=12)
        ax1.tick_params(colors='#00b4d8')
        ax1.set_facecolor('#1a1f3a')
        
        # Rounds impact
        ax2.plot(rounds, throughputs, 'o-', color='#00f5d4', linewidth=2, markersize=10)
        ax2.set_xlabel('Number of Rounds', color='#00b4d8')
        ax2.set_ylabel('Throughput (MB/s)', color='#00b4d8')
        ax2.set_title('Security Rounds vs Performance', color='#ff006e', fontsize=12)
        ax2.tick_params(colors='#00b4d8')
        ax2.set_facecolor('#1a1f3a')
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        canvas = FigureCanvasTkAgg(fig, self.perf_graph_canvas)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        self.perf_text.insert(tk.END, "📊 ANALYSIS:\n")
        self.perf_text.insert(tk.END, f"AES-256 is {results['AES-128']['throughput']/results['AES-256']['throughput']:.2f}x slower than AES-128\n")
        self.perf_text.insert(tk.END, "AES-256 provides 2^128 vs 2^256 security strength\n")
        self.perf_text.insert(tk.END, "For most applications, AES-128 is sufficient\n")
        
        self.status_label.config(text="⚡ Benchmark complete | AES-256 provides strongest security with minimal performance impact")

def main():
    root = tk.Tk()
    app = AESAdvancedSuite(root)
    root.mainloop()

if __name__ == "__main__":
    print("""
    ╔═══════════════════════════════════════════════════════════════════════╗
    ║         AES ADVANCED ENCRYPTION SUITE - INITIALIZING...              ║
    ║                                                                       ║
    ║     Features:                                                         ║
    ║     ✓ ECB/CBC/CTR mode comparison with image encryption              ║
    ║     ✓ Avalanche effect visualization (1-bit IV change)               ║
    ║     ✓ Nonce-reuse vulnerability demonstration                        ║
    ║     ✓ AES-128/192/256 performance benchmark (10 MB)                  ║
    ║     ✓ Interactive graphs with matplotlib                             ║
    ║                                                                       ║
    ║     Starting GUI...                                                  ║
    ╚═══════════════════════════════════════════════════════════════════════╝
    """)
    main()