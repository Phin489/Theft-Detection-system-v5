"""
The Eye - YOLOv11 Theft Detection Module
Handles real-time object detection using Ultralytics YOLOv11
"""

import cv2
import numpy as np
from ultralytics import YOLO
from typing import List, Dict, Tuple, Optional
import os

class TheftDetector:
    """YOLOv11-based theft detection system"""
    
    def __init__(self, model_path: Optional[str] = None):
        """
        Initialize the theft detector
        
        Args:
            model_path: Path to custom YOLOv11 model weights (.pt file)
                       If None, uses pre-trained YOLOv11 model
        """
        self.model = None
        self.model_path = model_path
        
        # Theft-related classes (COCO dataset classes that might indicate theft)
        # You can customize these based on your training data
        self.theft_classes = {
            'person': 0,
            'handbag': 26,
            'backpack': 24,
            'suitcase': 28,
            'bottle': 39,
            'cup': 41,
            'box': 47,
        }
        
        # Suspicious behavior patterns
        self.suspicious_actions = [
            'concealment',  # Item hidden in pocket/bag
            'rapid_movement',  # Quick grabbing
            'loitering',  # Extended presence
        ]
        
        self.load_model()
    
    def load_model(self):
        """Load YOLOv11 model with optimizations for speed"""
        try:
            if self.model_path and os.path.exists(self.model_path):
                print(f"Loading custom model from {self.model_path}")
                self.model = YOLO(self.model_path)
            else:
                # Use pre-trained YOLOv11 nano model (optimized for speed)
                print("Loading YOLOv11 nano model (optimized for real-time)...")
                self.model = YOLO('yolo11n.pt')  # Nano version for best speed
            
            # Optimize model for inference speed
            # Use FP16 for faster computation if GPU available
            self.model.fuse()  # Fuse layers for efficiency
            
            print("✅ Model loaded and optimized!")
            
        except Exception as e:
            print(f"❌ Error loading model: {str(e)}")
            raise
    
    def detect(self, frame: np.ndarray, confidence: float = 0.5) -> List[Dict]:
        """
        Detect objects in a frame with optimized inference settings
        
        Args:
            frame: Input image frame (BGR format)
            confidence: Minimum confidence threshold
            
        Returns:
            List of detection dictionaries with 'class', 'confidence', 'bbox'
        """
        if self.model is None:
            return []
        
        try:
            # Optimize inference for speed
            results = self.model(
                frame, 
                conf=confidence, 
                verbose=False,
                imgsz=416,  # Smaller inference size for speed (480x480)
                half=True,  # Use FP16 if available for 2x speedup
                device=0,   # GPU device (0 = auto-detect, -1 = CPU)
                agnostic_nms=True,  # Faster NMS
                max_det=100  # Limit detections
            )
            
            detections = []
            
            for result in results:
                boxes = result.boxes
                
                for box in boxes:
                    # Get class ID and name
                    cls_id = int(box.cls[0])
                    cls_name = result.names[cls_id]
                    conf = float(box.conf[0])
                    
                    # Get bounding box coordinates
                    x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                    
                    # Check if this is a theft-related detection
                    is_theft_related = self._is_theft_related(cls_name, cls_id)
                    
                    detections.append({
                        'class': cls_name,
                        'class_id': cls_id,
                        'confidence': conf,
                        'bbox': [int(x1), int(y1), int(x2), int(y2)],
                        'is_theft_related': is_theft_related
                    })
            
            return detections
            
        except Exception as e:
            print(f"❌ Detection error: {str(e)}")
            return []
    
    def _is_theft_related(self, class_name: str, class_id: int) -> bool:
        """Check if detected object is theft-related"""
        # Check if it's a person (potential thief)
        if class_name == 'person':
            return True
        
        # Check if it's a concealable item
        concealable_items = ['handbag', 'backpack', 'suitcase', 'bottle', 'cup', 'box']
        if class_name.lower() in concealable_items:
            return True
        
        return False
    
    def detect_concealment(self, detections: List[Dict], frame: np.ndarray) -> bool:
        """
        Detect concealment behavior (item in pocket/bag)
        
        Args:
            detections: List of current detections
            frame: Current frame
            
        Returns:
            True if concealment detected
        """
        # Look for person + item interactions
        persons = [d for d in detections if d['class'] == 'person']
        items = [d for d in detections if d['is_theft_related'] and d['class'] != 'person']
        
        if len(persons) > 0 and len(items) > 0:
            # Check if item is near person's body region (pocket/bag area)
            for person in persons:
                px1, py1, px2, py2 = person['bbox']
                person_center_y = (py1 + py2) / 2
                
                for item in items:
                    ix1, iy1, ix2, iy2 = item['bbox']
                    item_center_y = (iy1 + iy2) / 2
                    
                    # Check if item is in person's torso region (concealment zone)
                    if py1 < item_center_y < py2:
                        # Item is in person's body region - possible concealment
                        return True
        
        return False
    
    def draw_results(self, frame: np.ndarray, detections: List[Dict]) -> np.ndarray:
        """
        Draw detection results on frame
        
        Args:
            frame: Input frame
            detections: List of detection dictionaries
            
        Returns:
            Annotated frame
        """
        annotated_frame = frame.copy()
        
        for det in detections:
            x1, y1, x2, y2 = det['bbox']
            class_name = det['class']
            confidence = det['confidence']
            is_theft = det['is_theft_related']
            
            # Choose color based on threat level
            if is_theft:
                color = (0, 0, 255)  # Red for theft-related
                thickness = 3
            else:
                color = (0, 255, 0)  # Green for normal
                thickness = 2
            
            # Draw bounding box
            cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), color, thickness)
            
            # Draw label
            label = f"{class_name}: {confidence:.2f}"
            if is_theft:
                label = f"🚨 {label}"
            
            # Label background
            (text_width, text_height), baseline = cv2.getTextSize(
                label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2
            )
            cv2.rectangle(
                annotated_frame,
                (x1, y1 - text_height - 10),
                (x1 + text_width, y1),
                color,
                -1
            )
            
            # Label text
            cv2.putText(
                annotated_frame,
                label,
                (x1, y1 - 5),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 255),
                2
            )
        
        return annotated_frame
    
    def get_detection_summary(self, detections: List[Dict]) -> Dict:
        """Get summary statistics of detections"""
        if not detections:
            return {
                'total': 0,
                'theft_related': 0,
                'persons': 0,
                'items': 0
            }
        
        theft_count = sum(1 for d in detections if d['is_theft_related'])
        person_count = sum(1 for d in detections if d['class'] == 'person')
        item_count = sum(1 for d in detections if d['is_theft_related'] and d['class'] != 'person')
        
        return {
            'total': len(detections),
            'theft_related': theft_count,
            'persons': person_count,
            'items': item_count
        }
