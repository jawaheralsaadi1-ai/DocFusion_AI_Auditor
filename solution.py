import cv2
import numpy as np
import re
import os

class DocFusionIntelligence:
    """
    Unified Intelligence Engine for Document Audit and Forgery Detection.
    Optimized Version: Better balance between sensitivity and real-world noise.
    """
    
    def __init__(self):
        # Regex to find currency-like numbers (e.g., 10.99, 150.00)
        self.price_pattern = r'\d+\.\d{2}'
        
        # Optimized Threshold: Raised from 500 to 1500 to account for 
        # natural camera noise in SROIE dataset.
        self.forgery_threshold = 1500 

    def analyze_pixel_consistency(self, image_path):
        """
        Analyzes the physical 'signature' of the document.
        Detects if text was digitally inserted or modified.
        """
        if not os.path.exists(image_path):
            return 0.0

        img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        if img is None:
            return 0.0
            
        # Calculate Laplacian variance to detect noise/tampering
        variance = cv2.Laplacian(img, cv2.CV_64F).var()
        return round(variance, 2)

    def extract_prices_from_text(self, text_input):
        """
        Extracts all numeric values that represent prices from OCR text.
        """
        if not text_input:
            return []
        
        found_prices = re.findall(self.price_pattern, str(text_input))
        return [float(p) for p in found_prices]

    def validate_math_logic(self, prices):
        """
        Business Logic: Checks if the detected 'Total' is equal to the sum of items.
        """
        if not prices or len(prices) < 2:
            # If we don't have enough data, we don't flag it as 'Failed'
            return {"is_valid": True, "margin": 0, "status": "Incomplete Data"}

        # Assume the largest number is the total
        detected_total = max(prices)
        items_sum = sum(prices) - detected_total
        
        # Check for matching with a small margin (0.1) for tax/rounding errors
        is_valid = abs(items_sum - detected_total) < 0.1
        margin = round(abs(items_sum - detected_total), 2)
        
        return {
            "is_valid": is_valid,
            "margin": margin,
            "status": "Verified" if is_valid else "Mathematical Inconsistency"
        }

    def analyze_document(self, image_path, ocr_text=""):
        """
        Main Entrance: Decision Engine with "Real-World" logic.
        """
        # 1. Visual Forensic Check
        v_score = self.analyze_pixel_consistency(image_path)
        
        # 2. Mathematical Logic Check
        prices = self.extract_prices_from_text(ocr_text)
        logic_report = self.validate_math_logic(prices)
        
        # 3. Decision Engine (The "Smart" Logic)
        
        # Case 1: Low noise AND correct math -> Pure Green
        if v_score < self.forgery_threshold and logic_report['is_valid']:
            verdict = "🟢 Verified"
            description = "Document meets all security and mathematical standards."
        
        # Case 2: Moderate noise BUT correct math -> Yellow (Safe but low quality)
        elif v_score < 3500 and logic_report['is_valid']:
            verdict = "🟡 Review Required"
            description = "Image quality is low (noise detected), but mathematical logic is consistent."
        
        # Case 3: High noise OR mathematical error -> Red
        else:
            verdict = "🔴 Suspicious"
            description = "Potential tampering detected in pixels or mathematical inconsistency."

        return {
            "status": verdict,
            "confidence_score": v_score,
            "logic_msg": logic_report['status'],
            "summary": description
        }

# End of solution.py