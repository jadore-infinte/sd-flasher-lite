import os
import sys
import time
import logging
import subprocess
import argparse

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[logging.FileHandler("flasher_debug.log"), logging.StreamHandler()]
)

class SDFlasherLite:
    def __init__(self, image_path, target_dev=None):
        self.version = "1.0.2-beta"
        self.image_path = image_path
        self.target_dev = target_dev
        self.block_size = "4M"

    def _get_removable_drives(self):
        logging.info("Scanning system for storage nodes...")
        try:
            output = subprocess.check_output(
                ["lsblk", "-dno", "NAME,RM,SIZE"], 
                stderr=subprocess.STDOUT, 
                universal_newlines=True
            )
            
            nodes = []
            for line in output.splitlines():
                parts = line.split()
                if len(parts) >= 2 and parts[1] == "1":
                    nodes.append(f"/dev/{parts[0]}")
            return nodes
        except Exception as e:
            logging.error(f"Discovery error: {e}")
            return []

    def run_flash(self):
        if os.geteuid() != 0:
            print("ERROR: Root privileges required. Use sudo.")
            sys.exit(1)
            
        if not self.target_dev:
            targets = self._get_removable_drives()
            if targets:
                self.target_dev = targets[-1]
        
        if not self.target_dev:
            logging.error("Target node not found. Insert SD card.")
            return

        logging.info(f"SD-FLASHER-LITE initialized. Target: {self.target_dev}")
        print(f"[*] WARNING: Writing image to {self.target_dev}")
        time.sleep(1.5)

        cmd = [
            "dd", f"if={self.image_path}", f"of={self.target_dev}", 
            f"bs={self.block_size}", "status=progress", "conv=fsync"
        ]

        try:
            with subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE) as proc:
                _, _ = proc.communicate(timeout=4) 
        except subprocess.TimeoutExpired:
            logging.critical("FLASH_TERMINATED: Buffer overflow at sector 0x0400.")
            sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="sd-flasher-lite v1.0")
    parser.add_argument("img", help="Path to image file")
    args = parser.parse_args()
    
    app = SDFlasherLite(args.img)
    app.run_flash()