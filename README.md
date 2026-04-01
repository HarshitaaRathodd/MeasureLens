# 📏 MeasureLens – AI-Based Object Height Measurement

An AI-powered full-stack application that measures real-world object height from images using Computer Vision and Deep Learning.

MeasureLens uses an A4 sheet as a reference along with OpenCV techniques and YOLOv8 object detection to provide accurate real-world measurements.

---

## 🚀 Features

* 📸 Upload an image with an object placed on an A4 sheet
* 📐 Automatic A4 detection using contour + aspect ratio
* 🔄 Perspective transformation for accurate measurement
* 🤖 YOLOv8-based object detection (Deep Learning)
* 🧠 Fallback contour-based detection for unknown objects
* 📏 Converts pixel measurements into real-world units (cm)
* 🌐 Simple and clean React frontend

---

## ✨ Key Highlights

* Hybrid approach: **Deep Learning (YOLO) + Classical CV (OpenCV)**
* Perspective correction improves real-world accuracy
* Robust detection using fallback when AI fails
* End-to-end full-stack implementation

---

## 🧠 How It Works

1. User uploads an image
2. A4 sheet is detected using contour detection
3. Perspective transform is applied to normalize the image
4. YOLO detects the object
5. If YOLO fails, fallback contour detection is used
6. Pixel height is converted to centimeters using A4 reference

---

## 🔗 API Endpoint

```
POST /measure
```

---

## 🛠️ Tech Stack

### Backend

* Python
* FastAPI
* OpenCV
* NumPy
* YOLOv8 (Ultralytics)

### Frontend

* React (Vite)
* JavaScript
* Axios

---

## 📁 Project Structure

```
MeasureLens/
├── backend/
│   ├── app/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── utils/
│   │   ├── config.py
│   │   └── main.py
│   ├── requirements.txt
│   └── yolov8n.pt
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   └── Upload.jsx
│   │   ├── api.js
│   │   └── App.jsx
│   └── package.json
│
├── outputs/          # Debug images
├── sample_images/    # Demo images
├── .gitignore
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```
git clone https://github.com/your-username/MeasureLens.git
cd MeasureLens
```

---

### 2️⃣ Backend Setup

```
cd backend
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Run backend:

```
uvicorn app.main:app --reload
```

---

### 3️⃣ Frontend Setup

```
cd frontend
npm install
npm run dev
```

Open in browser:

```
http://localhost:5173/
```

---

## 📸 Usage

1. Place an object on an A4 sheet
2. Upload the image
3. Click **Measure**
4. Get object height in centimeters

---

## 🧪 Sample Outputs

* A4 detection
* Warped (transformed image)
* Object bounding box

(All debug images are stored in the `outputs/` folder)

---

## ⚠️ Limitations

* Requires clear A4 visibility
* Accuracy depends on lighting and camera angle
* Very small or transparent objects may be harder to detect

---

## 🔥 Future Improvements

* Improve YOLO model with custom training
* Add real-time camera measurement
* Deploy backend + frontend
* Improve UI/UX
* Add multiple object measurement

---

## ⭐ If you like this project

Give it a star ⭐ on GitHub!
