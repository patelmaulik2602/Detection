from ultralytics import YOLO
import os

# 🧩 Paths
data_yaml = r"C:\Users\Admin\Desktop\A_Maulik\Pistol_Knife_Detection\Pistol_Knife.yaml"   # your dataset yaml file
project_dir = r"C:\Users\Admin\Desktop\A_Maulik\Pistol_Knife_Detection\runs"          # where results will be saved
run_name = "Pistol_Knife_Tank_train"                                       # training folder name

# 📁 Check for existing training checkpoint
last_ckpt = os.path.join(project_dir, run_name, "weights", "last.pt")

# 🚀 Continue training if last checkpoint exists
if os.path.exists(last_ckpt):
    print("🔁 Resuming training from last checkpoint...")
    model = YOLO(last_ckpt)
    results = model.train(
        data=data_yaml,
        epochs=100,         # total epochs
        imgsz=640,          # image size
        batch=16,           # batch size
        workers=4,          # CPU workers for loading data
        project=project_dir,
        name=run_name,
        resume=True         # continue previous training
    )

# 🆕 Start fresh training if no checkpoint found
else:
    print("🆕 Starting new training...")
    model = YOLO("yolov8m.pt")   # medium model (balanced accuracy/speed)
    results = model.train(
        data=data_yaml,
        epochs=100,
        imgsz=640,
        batch=16,
        workers=4,
        project=project_dir,
        name=run_name
    )

print("\n✅ Training Complete!")
print(f"📁 Results saved at: {results.save_dir}")
print(f"🏋️ Best weights: {os.path.join(results.save_dir, 'weights', 'best.pt')}")
print(f"💾 Last checkpoint: {os.path.join(results.save_dir, 'weights', 'last.pt')}")
