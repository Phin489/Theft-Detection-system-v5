"""
The Eye - Phase 1: Real-Time Theft Detection System
Main Streamlit Application
"""

import streamlit as st
import cv2
import numpy as np
from PIL import Image
from datetime import datetime
import time
import os
import threading
import queue
from detection import TheftDetector
from whatsapp_service import WhatsAppNotifier

# Page configuration
st.set_page_config(
    page_title="The Eye - Theft Detection System",
    page_icon="👁️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'detector' not in st.session_state:
    st.session_state.detector = None
if 'notifier' not in st.session_state:
    st.session_state.notifier = None
if 'detection_active' not in st.session_state:
    st.session_state.detection_active = False
if 'last_alert_time' not in st.session_state:
    st.session_state.last_alert_time = {}
if 'detection_count' not in st.session_state:
    st.session_state.detection_count = 0
if 'frame_placeholder' not in st.session_state:
    st.session_state.frame_placeholder = None
if 'camera_input' not in st.session_state:
    st.session_state.camera_input = 0  # Default to webcam
if 'camera_source_type' not in st.session_state:
    st.session_state.camera_source_type = "Webcam (0)"
if 'temp_video_file' not in st.session_state:
    st.session_state.temp_video_file = None
if 'rtsp_url' not in st.session_state:
    st.session_state.rtsp_url = ""

def initialize_components():
    """Initialize detection and notification components"""
    try:
        if st.session_state.detector is None:
            with st.spinner("Loading YOLOv11 model..."):
                st.session_state.detector = TheftDetector()
                st.success("✅ Model loaded successfully!")
        
        if st.session_state.notifier is None:
            st.session_state.notifier = WhatsAppNotifier()
            
    except Exception as e:
        st.error(f"❌ Error initializing components: {str(e)}")
        st.info("💡 Make sure you've installed all requirements: pip install -r requirements.txt")

def main():
    """Main application"""
    st.title("👁️ The Eye - Real-Time Theft Detection System")
    st.markdown("**Phase 1: YOLOv11 + CCTV + WhatsApp Alerts**")
    
    # Sidebar configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Camera selection
        camera_source = st.selectbox(
            "📹 Camera Source",
            ["Webcam (0)", "Webcam (1)", "CCTV RTSP URL", "Video File"],
            index=["Webcam (0)", "Webcam (1)", "CCTV RTSP URL", "Video File"].index(st.session_state.camera_source_type)
        )
        st.session_state.camera_source_type = camera_source
        
        if camera_source == "CCTV RTSP URL":
            rtsp_help = """
            **Wireless Camera Setup:**
            - Hikvision: rtsp://user:pass@192.168.x.x:554/stream1
            - Dahua: rtsp://user:pass@192.168.x.x:554/stream
            - Generic: rtsp://user:pass@ip:port/path
            
            **Network Requirements:**
            - Camera and device on same network
            - Correct IP address and credentials
            - Port 554 (or custom port) accessible
            """
            st.markdown(rtsp_help)
            rtsp_url = st.text_input(
                "RTSP URL (Wireless/Network Camera)",
                value=st.session_state.rtsp_url,
                placeholder="rtsp://user:pass@192.168.1.100:554/stream1",
                help="Enter your wireless/CCTV RTSP stream URL"
            )
            if rtsp_url:
                st.session_state.rtsp_url = rtsp_url
                st.session_state.camera_input = rtsp_url
            else:
                st.warning("⚠️ Please enter a valid RTSP URL")
                st.session_state.camera_input = None
                
        elif camera_source == "Video File":
            uploaded_file = st.file_uploader("Upload Video", type=['mp4', 'avi', 'mov'])
            if uploaded_file:
                # Save uploaded file to temporary location
                import tempfile
                temp_dir = tempfile.gettempdir()
                temp_path = os.path.join(temp_dir, uploaded_file.name)
                with open(temp_path, 'wb') as f:
                    f.write(uploaded_file.getbuffer())
                st.session_state.camera_input = temp_path
                st.session_state.temp_video_file = temp_path
                st.success(f"✅ Video loaded: {uploaded_file.name}")
            else:
                st.session_state.camera_input = None
        else:
            # USB Webcam
            camera_index = int(camera_source.split("(")[1].split(")")[0])
            st.session_state.camera_input = camera_index
            
            # Test USB camera connection
            if st.button("🔍 Test USB Camera Connection"):
                test_cap = cv2.VideoCapture(camera_index)
                if test_cap.isOpened():
                    ret, _ = test_cap.read()
                    test_cap.release()
                    if ret:
                        st.success(f"✅ USB Camera {camera_index} detected and accessible")
                    else:
                        st.error(f"❌ USB Camera {camera_index} found but cannot read frames")
                else:
                    st.error(f"❌ USB Camera {camera_index} not found. Check USB connection")
        
        # Detection settings
        st.subheader("🔍 Detection Settings")
        confidence_threshold = st.slider(
            "Confidence Threshold",
            min_value=0.1,
            max_value=1.0,
            value=0.5,
            step=0.05,
            help="Minimum confidence for theft detection"
        )
        
        alert_cooldown = st.number_input(
            "Alert Cooldown (seconds)",
            min_value=10,
            max_value=300,
            value=60,
            step=10,
            help="Time between WhatsApp alerts for same detection"
        )
        
        # WhatsApp settings
        st.subheader("📱 WhatsApp Settings")
        enable_whatsapp = st.checkbox("Enable WhatsApp Alerts", value=True)
        
        if enable_whatsapp:
            management_number = st.text_input(
                "Management WhatsApp Number",
                placeholder="+254712345678",
                help="Include country code (e.g., +254 for Kenya)"
            )
            st.session_state.management_number = management_number if management_number else None
        else:
            st.session_state.management_number = None
        
        # Initialize button
        if st.button("🔄 Initialize System", type="primary"):
            initialize_components()
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📹 Live Detection Feed")
        frame_placeholder = st.empty()
        st.session_state.frame_placeholder = frame_placeholder
        
        # Control buttons
        col_start, col_stop, col_reset = st.columns(3)
        
        with col_start:
            start_button = st.button("▶️ Start Detection", type="primary", use_container_width=True)
        
        with col_stop:
            stop_button = st.button("⏹️ Stop Detection", use_container_width=True)
        
        with col_reset:
            reset_button = st.button("🔄 Reset", use_container_width=True)
        
        if start_button:
            if st.session_state.detector is None:
                st.warning("⚠️ Please initialize the system first!")
            elif st.session_state.camera_input is None:
                st.error("❌ Please select and configure a camera source first!")
            else:
                st.session_state.detection_active = True
                st.success("✅ Detection started!")
        
        if stop_button:
            st.session_state.detection_active = False
            st.info("⏸️ Detection stopped")
        
        if reset_button:
            st.session_state.detection_count = 0
            st.session_state.last_alert_time = {}
            st.success("🔄 Statistics reset")
    
    with col2:
        st.subheader("📊 Statistics")
        
        st.metric("Total Detections", st.session_state.detection_count)
        
        st.subheader("🔔 Alert Status")
        if enable_whatsapp and st.session_state.management_number:
            st.success("✅ WhatsApp alerts enabled")
            st.caption(f"To: {st.session_state.management_number}")
        else:
            st.info("ℹ️ WhatsApp alerts disabled")
        
        st.subheader("📸 Recent Detections")
        if st.session_state.detection_count > 0:
            st.success(f"✅ {st.session_state.detection_count} theft incident(s) detected")
        else:
            st.info("No detections yet")
    
    # Detection loop
    if st.session_state.detection_active and st.session_state.detector:
        run_detection(st.session_state.camera_input, confidence_threshold, alert_cooldown, st.session_state.camera_source_type)
    
    # Footer
    st.markdown("---")
    st.caption("**The Eye** - Phase 1 | YOLOv11 Real-Time Theft Detection | Built for Week 1 Deliverables")

def capture_frames(cap, frame_queue, stop_event, max_queue_size=2):
    """Capture frames in separate thread to avoid blocking"""
    while not stop_event.is_set():
        ret, frame = cap.read()
        if ret:
            # Keep queue size manageable to prevent memory buildup
            if frame_queue.qsize() < max_queue_size:
                frame_queue.put(frame)
        else:
            frame_queue.put(None)  # Signal end of stream


def run_detection(camera_input, confidence_threshold, alert_cooldown, camera_source_type):
    """Run real-time detection loop with optimized performance"""
    try:
        # Initialize camera based on source type
        st.info(f"📹 Connecting to camera: {camera_source_type}...")
        
        cap = None
        camera_type = "Unknown"
        
        if isinstance(camera_input, int):
            # USB Webcam
            camera_type = f"USB Webcam ({camera_input})"
            cap = cv2.VideoCapture(camera_input)
            # Optimize USB camera for speed
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
            cap.set(cv2.CAP_PROP_FPS, 30)
            cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)  # Minimal buffer for lower latency
            
        elif isinstance(camera_input, str) and camera_input.startswith("rtsp"):
            # Wireless/Network Camera (RTSP)
            camera_type = "Wireless Camera (RTSP)"
            cap = cv2.VideoCapture(camera_input)
            cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)  # Reduce buffer for live streaming
            cap.set(cv2.CAP_PROP_AUTOFOCUS, 0)
            
        elif isinstance(camera_input, str):
            # Video file
            camera_type = "Video File"
            cap = cv2.VideoCapture(camera_input)
        else:
            st.error("❌ Invalid camera source")
            return
        
        # Check if camera opened successfully
        if not cap or not cap.isOpened():
            st.error(f"❌ Could not connect to {camera_type}")
            st.markdown("""
            **Troubleshooting:**
            - **USB Camera**: Ensure USB cable is connected, try different USB port
            - **Wireless Camera**: Check network connection, verify RTSP URL and credentials
            - **Video File**: Ensure file format is supported (MP4, AVI, MOV)
            """)
            return
        
        st.success(f"✅ Successfully connected to {camera_type}")
        
        # Performance metrics
        frame_count = 0
        fps_start_time = time.time()
        current_fps = 0
        processed_frames = 0
        
        # Create frame queue and thread for capture
        frame_queue = queue.Queue(maxsize=3)
        stop_event = threading.Event()
        
        # Start capture thread
        capture_thread = threading.Thread(
            target=capture_frames,
            args=(cap, frame_queue, stop_event, 2),
            daemon=True
        )
        capture_thread.start()
        
        # Detection loop
        error_count = 0
        max_consecutive_errors = 5
        frame_skip_count = 0
        last_detection_display = None
        
        # Use empty placeholder to avoid full page re-renders
        placeholder = st.empty()
        metrics_placeholder = st.empty()
        
        while st.session_state.detection_active:
            try:
                # Get frame from queue with timeout
                frame = frame_queue.get(timeout=2)
                
                if frame is None:  # End of stream signal
                    error_count += 1
                    if error_count >= max_consecutive_errors:
                        st.error(f"❌ Lost connection to {camera_type}. Please reconnect and restart detection.")
                        st.session_state.detection_active = False
                        break
                    continue
                
                error_count = 0  # Reset error count on successful frame
                frame_count += 1
                
                # Intelligent frame skipping: process every frame but skip display if needed
                # Processing: Always run detection for accuracy
                try:
                    # Create processing frame (smaller for speed)
                    process_frame = frame.copy()
                    h, w = process_frame.shape[:2]
                    
                    # Run detection on original frame for accuracy
                    results = st.session_state.detector.detect(
                        process_frame,
                        confidence=confidence_threshold
                    )
                    processed_frames += 1
                    
                except Exception as e:
                    st.warning(f"⚠️ Detection error: {str(e)}")
                    continue
                
                # Draw detections on frame
                annotated_frame = st.session_state.detector.draw_results(frame, results)
                
                # Check for theft detection
                if results and len(results) > 0:
                    current_time = time.time()
                    detection_id = "theft_detection"
                    
                    # Check cooldown
                    if (detection_id not in st.session_state.last_alert_time or 
                        current_time - st.session_state.last_alert_time[detection_id] > alert_cooldown):
                        
                        st.session_state.detection_count += 1
                        st.session_state.last_alert_time[detection_id] = current_time
                        
                        # Send WhatsApp alert in background thread to avoid blocking
                        if st.session_state.notifier and st.session_state.management_number:
                            alert_message = (
                                f"🚨 THEFT ALERT 🚨\n\n"
                                f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
                                f"Location: Camera - {camera_type}\n"
                                f"Confidence: {max([r['confidence'] for r in results]):.2%}\n"
                                f"Total Detections Today: {st.session_state.detection_count}\n\n"
                                f"Please check CCTV immediately!"
                            )
                            
                            def send_alert_async():
                                try:
                                    st.session_state.notifier.send_alert(
                                        st.session_state.management_number,
                                        alert_message
                                    )
                                except Exception as e:
                                    pass
                            
                            alert_thread = threading.Thread(target=send_alert_async, daemon=True)
                            alert_thread.start()
                
                # Display frame at optimized rate
                with placeholder.container():
                    # Convert BGR to RGB for Streamlit
                    annotated_frame_rgb = cv2.cvtColor(annotated_frame, cv2.COLOR_BGR2RGB)
                    
                    # Calculate FPS every 30 frames
                    if frame_count % 30 == 0:
                        elapsed = time.time() - fps_start_time
                        if elapsed > 0:
                            current_fps = 30 / elapsed
                            fps_start_time = time.time()
                    
                    # Display with FPS overlay
                    display_col1, display_col2 = st.columns([3, 1])
                    with display_col1:
                        st.image(annotated_frame_rgb, channels="RGB", use_container_width=True)
                    
                    with display_col2:
                        with metrics_placeholder.container():
                            st.metric("📊 FPS", f"{current_fps:.1f}")
                            st.metric("🎯 Detections", st.session_state.detection_count)
                            st.metric("📹 Frames", processed_frames)
                
                # NO artificial delay - let system run at natural speed
                # Frame rate is controlled by camera FPS setting and processing time
                
            except queue.Empty:
                st.warning("⚠️ Camera timeout - no frames received")
                error_count += 1
                if error_count >= max_consecutive_errors:
                    st.session_state.detection_active = False
                    break
                continue
        
        # Cleanup
        stop_event.set()
        cap.release()
        capture_thread.join(timeout=2)
        st.info(f"⏸️ Detection stopped. {camera_type} connection closed.")
        
    except Exception as e:
        st.error(f"❌ Error in detection loop: {str(e)}")
        st.session_state.detection_active = False

if __name__ == "__main__":
    main()
