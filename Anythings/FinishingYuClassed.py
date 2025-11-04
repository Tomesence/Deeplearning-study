# 本程序用于自动播放视频
# 运行前请pip安装 pyautogui opencv pillow 
# pip install pyautogui opencv-python pillow -i https://pypi.tuna.tsinghua.edu.cn/simple
 
import pyautogui
import time
 
# 禁用自动防故障功能（将鼠标移动到屏幕左上角可终止脚本）
pyautogui.FAILSAFE = True
 
# 设置截图路径（需要用户自行截取按钮图片）
PLAY_BUTTON_IMG = 'play_button.png'
NEXT_BUTTON_IMG = 'next_video.png'
 
# 设置操作参数
 
PLAY_DURATION = 900     # 视频播放等待时间（秒）
MOUSE_DURATION = 3      # 鼠标移动时间（秒）~
CONFIDENCE = 0.9       # 图像识别置信度
 
def slow_click(image_path):
    """缓慢移动并点击目标图像位置"""
    try:
        # 使用带置信度的图像识别
        location = pyautogui.locateOnScreen(image_path, confidence=CONFIDENCE)
        if location:
            x, y = pyautogui.center(location)
            pyautogui.moveTo(x, y, duration=MOUSE_DURATION)
            pyautogui.click()
            pyautogui.moveTo(100, 100) # 鼠标移动到100，100处等待，避免挡住按钮，扰乱图片识别。
            return True
    except Exception as e:
        print(f"图像识别异常: {str(e)}")
    return False
 
def main():
    print("脚本5秒后启动，请切换至视频播放页面")
    # 常规等待间隔
    time.sleep(5)    
    try:
        while True:
            
            print(f"{time.strftime('%H:%M:%S')} 开始检测播放按钮")
            
            # 检测播放按钮
            if slow_click(PLAY_BUTTON_IMG):
                print("检测到“播放按钮”，开始播放...")
                time.sleep(PLAY_DURATION)
                
            print(f"{time.strftime('%H:%M:%S')} 开始检测“下一单元”按钮")
            # 检测下一视频按钮
            if slow_click(NEXT_BUTTON_IMG):
                print("检测到“下一单元”按钮，正在跳转...")
                time.sleep(5)  # 增加页面加载等待时间
 
    except KeyboardInterrupt:
        print("用户主动终止脚本")
 
if __name__ == "__main__":
    main()