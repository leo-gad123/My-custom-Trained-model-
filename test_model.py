from ultralytics import YOLO

model = YOLO(r"C:\Users\ESSA\Documents\dataset\test\best.pt")

result=model("1.mp4",show = True,save=True)
print(f"result:{result}")