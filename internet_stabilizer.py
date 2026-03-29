#!/usr/bin/env python3
# Termux Internet Optimizer (No Root)
# Created by EMPTYBEATS

import subprocess
import time
import threading
import socket
import os

class TermuxOptimizer:
    def __init__(self):
        self.preferred_dns = ["1.1.1.1", "8.8.8.8", "208.67.222.222"]
        self.running = False
        self.test_host = "google.com"

    def run_command(self, cmd):
        """Run shell commands safely"""
        try:
            return subprocess.run(cmd, shell=True,
                                stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE,
                                text=True)
        except Exception as e:
            print(f"[!] Command error: {e}")
            return None

    def set_dns(self):
        """Set DNS using Termux's resolv.conf"""
        print("\n[+] Setting DNS servers...")
        try:
            resolv_path = "/data/data/com.termux/files/usr/etc/resolv.conf"
            with open(resolv_path, "w") as f:
                for dns in self.preferred_dns:
                    f.write(f"nameserver {dns}\n")
            print(f"[✓] DNS set to: {', '.join(self.preferred_dns)}")
        except Exception as e:
            print(f"[-] DNS setup failed: {e}")

    def test_connection(self):
        """Test internet connection quality"""
        print("\n[+] Testing connection...")
        try:
            # Ping test
            ping = self.run_command(f"ping -c 4 {self.test_host}")
            if ping and ping.returncode == 0:
                print("[✓] Connection active")
                return True
            else:
                print("[-] Connection issues detected")
                return False
        except Exception as e:
            print(f"[-] Connection test failed: {e}")
            return False

    def optimize_connection(self):
        """Run connection optimizations"""
        print("\n[+] Running optimizations...")

        # Clear DNS cache
        self.run_command("ndc resolver flushdefaultif")

        # Restart WiFi (Termux method)
        self.run_command("svc wifi disable && sleep 3 && svc wifi enable")

        print("[✓] Connection optimization complete")

    def monitor_connection(self):
        """Continuously monitor connection"""
        while self.running:
            if not self.test_connection():
                print("[!] Connection problem detected - optimizing...")
                self.optimize_connection()
            time.sleep(10)  # Check every 10 seconds

    def start(self):
        """Start the optimizer"""
        self.running = True
        print("""
        ███████╗███╗   ██╗███╗   ██╗██╗   ██╗███████╗
        ██╔════╝████╗  ██║████╗  ██║██║   ██║██╔════╝
        █████╗  ██╔██╗ ██║██╔██╗ ██║██║   ██║█████╗
        ██╔══╝  ██║╚██╗██║██║╚██╗██║╚██╗ ██╔╝██╔══╝
        ███████╗██║ ╚████║██║ ╚████║ ╚████╔╝ ███████╗
        ╚══════╝╚═╝  ╚═══╝╚═╝  ╚═══╝  ╚═══╝  ╚══════╝

        Termux Internet Optimizer (No Root)
        Created by EMPTYBEATS
        """)

        # Initial setup
        self.set_dns()

        # Start monitoring
        monitor_thread = threading.Thread(target=self.monitor_connection, daemon=True)
        monitor_thread.start()

        try:
            while self.running:
                time.sleep(1)
        except KeyboardInterrupt:
            self.stop()

    def stop(self):
        """Stop the optimizer"""
        self.running = False
        print("\n[!] Stopping optimizer...")
        print("[✓] Optimizer stopped")

if __name__ == "__main__":
    optimizer = TermuxOptimizer()
    optimizer.start()


