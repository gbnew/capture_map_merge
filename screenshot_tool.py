import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import pyautogui
import PIL.ImageGrab
import time
import os
from datetime import datetime
import threading

class ScreenshotTool:
    def __init__(self, root):
        self.root = root
        self.root.title("地图合并工具 by gbnew v1.0")
        self.root.geometry("380x550")
        self.root.resizable(False, False)

        # 设置窗口图标（如果有的话）
        try:
            self.root.iconbitmap('icon.ico')
        except:
            pass

        self.setup_ui()

    def setup_ui(self):
        # 主框架
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # 标题
        title_label = ttk.Label(main_frame, text="地图合并工具",
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

        # 截图区域设置
        region_frame = ttk.LabelFrame(main_frame, text="截图区域设置", padding="10")
        region_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))


        # 自定义坐标输入框
        self.custom_coords_frame = ttk.Frame(region_frame)
        self.custom_coords_frame.grid(row=1, column=0, columnspan=3, pady=(10, 0), sticky=(tk.W, tk.E))


        ttk.Label(self.custom_coords_frame, text="X:").grid(row=0, column=0, padx=(0, 5), pady=(0, 5))  # 添加 pady
        self.coord_x = tk.StringVar(value="0")
        ttk.Entry(self.custom_coords_frame, textvariable=self.coord_x, width=8).grid(row=0, column=1, padx=(0, 10), pady=(0, 5))

        ttk.Label(self.custom_coords_frame, text="Y:").grid(row=0, column=2, padx=(0, 5), pady=(0, 5))
        self.coord_y = tk.StringVar(value="0")
        ttk.Entry(self.custom_coords_frame, textvariable=self.coord_y, width=8).grid(row=0, column=3, padx=(0, 10), pady=(0, 5))

        ttk.Label(self.custom_coords_frame, text="宽度:").grid(row=1, column=0, padx=(0, 5), pady=(5, 0))  # 注意这里是 (5, 0)，上边距
        self.coord_width = tk.StringVar(value="800")
        ttk.Entry(self.custom_coords_frame, textvariable=self.coord_width, width=8).grid(row=1, column=1, padx=(0, 10), pady=(5, 0))

        ttk.Label(self.custom_coords_frame, text="高度:").grid(row=1, column=2, padx=(0, 5), pady=(5, 0))
        self.coord_height = tk.StringVar(value="600")
        ttk.Entry(self.custom_coords_frame, textvariable=self.coord_height, width=8).grid(row=1, column=3, pady=(5, 0))
        #横向、纵向重复次数
        ttk.Label(self.custom_coords_frame, text="横向重复次数:").grid(row=2, column=0, padx=(0, 5), pady=(5, 0))
        self.coord_x_repeat = tk.StringVar(value="2")
        ttk.Entry(self.custom_coords_frame, textvariable=self.coord_x_repeat, width=8).grid(row=2, column=1, padx=(0, 10), pady=(5, 0))
        ttk.Label(self.custom_coords_frame, text="纵向重复次数:").grid(row=2, column=2, padx=(0, 5), pady=(5, 0))
        self.coord_y_repeat = tk.StringVar(value="2")
        ttk.Entry(self.custom_coords_frame, textvariable=self.coord_y_repeat, width=8).grid(row=2, column=3, pady=(5, 0))


        # 延时设置（原来的位置2，现在变为2）
        delay_frame = ttk.LabelFrame(main_frame, text="延时设置(秒)", padding="10")
        delay_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))

        self.delay_var = tk.IntVar(value=0.5)
        delay_spinbox = ttk.Spinbox(delay_frame, from_=0, to=30,
                                   textvariable=self.delay_var, width=10)
        delay_spinbox.grid(row=0, column=0, padx=(0, 10))
        ttk.Label(delay_frame, text="秒后截图").grid(row=0, column=1)

        # 文件格式选择（原来的位置3，现在变为3）
        format_frame = ttk.LabelFrame(main_frame, text="保存格式", padding="10")
        format_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))

        self.format_var = tk.StringVar(value="png")
        formats = [("PNG (*.png)", "png"), ("JPEG (*.jpg)", "jpg"),
                  ("BMP (*.bmp)", "bmp"), ("TIFF (*.tiff)", "tiff")]

        format_combo = ttk.Combobox(format_frame, textvariable=self.format_var,
                                   values=[f[0] for f in formats], state="readonly", width=15)
        format_combo.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E))
        format_combo.set("PNG (*.png)")

        # 保存路径设置（原来的位置4，现在变为4）
        path_frame = ttk.LabelFrame(main_frame, text="保存路径", padding="10")
        path_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))

        self.save_path = tk.StringVar(value=os.getcwd())  # 默认保存路径为当前运行目录
        path_entry = ttk.Entry(path_frame, textvariable=self.save_path, width=30)
        path_entry.grid(row=0, column=0, padx=(0, 5))

        browse_btn = ttk.Button(path_frame, text="浏览", command=self.browse_folder)
        browse_btn.grid(row=0, column=1)

        # 操作按钮（原来的位置5，现在变为5）
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=5, column=0, columnspan=2, pady=20)

        self.capture_btn = ttk.Button(button_frame, text="设置捕获区域",
                                     command=self.set_captureArea, style="Accent.TButton")
        self.capture_btn.pack(side=tk.LEFT, padx=(0, 10))
        self.capture_btn = ttk.Button(button_frame, text="开始截图",
                                     command=self.start_capture, style="Accent.TButton")
        self.capture_btn.pack(side=tk.LEFT, padx=(0, 10))

        preview_btn = ttk.Button(button_frame, text="打开保存路径", command=self.open_save_path)
        preview_btn.pack(side=tk.LEFT)

        # 进度条（原来的位置6，现在变为6）
        self.progress = ttk.Progressbar(main_frame, mode='determinate')
        self.progress.grid(row=6, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))

        # 状态标签（原来的位置7，现在变为7）
        self.status_var = tk.StringVar(value="就绪")
        status_label = ttk.Label(main_frame, textvariable=self.status_var)
        status_label.grid(row=7, column=0, columnspan=2, pady=(10, 0))







    def browse_folder(self):
        folder = filedialog.askdirectory(initialdir=self.save_path.get())
        if folder:
            self.save_path.set(folder)





    def set_captureArea(self):
        #设置捕获取区域
        self.root.iconify()  # 最小化主窗口到任务栏


        try:
            # 使用tkinter创建透明的选择窗口
            import tkinter as tk
            from PIL import ImageGrab

            # 创建全屏透明窗口用于区域选择
            selector = tk.Tk()
            selector.attributes('-fullscreen', True)
            selector.attributes('-alpha', 0.3)  # 半透明
            selector.configure(bg='gray')
            selector.title("选择截图区域")

            # 创建画布用于绘制选择框
            canvas = tk.Canvas(selector, cursor='crosshair', bg='gray')
            canvas.pack(fill='both', expand=True)

            # 选择坐标变量
            start_x = start_y = end_x = end_y = 0
            rect = None
            coord_label = None  # 用于显示坐标信息的标签
            start_point_marker = None  # 起点标记
            start_point_text = None    # 起点坐标文本

            def update_coordinates(event):
                """更新坐标显示"""
                nonlocal coord_label
                if coord_label:
                    canvas.delete(coord_label)

                # 计算当前区域大小
                if start_x != 0 and start_y != 0:
                    current_width = abs(event.x - start_x)
                    current_height = abs(event.y - start_y)
                    coord_text = f"起点: ({start_x}, {start_y}) 当前: ({event.x}, {event.y}) 大小: {current_width}×{current_height}"
                else:
                    coord_text = f"当前位置: ({event.x}, {event.y})"

                # 在鼠标附近显示坐标信息
                coord_label = canvas.create_text(
                    event.x + 20, event.y - 20,
                    text=coord_text,
                    fill='white',
                    font=('Arial', 10, 'bold'),
                    anchor='w'
                )

            def draw_start_point(x, y):
                """绘制起点标记"""
                nonlocal start_point_marker, start_point_text
                # 删除旧的标记
                if start_point_marker:
                    canvas.delete(start_point_marker)
                if start_point_text:
                    canvas.delete(start_point_text)

                # 绘制新的起点标记（红色十字）
                marker_size = 10
                start_point_marker = canvas.create_line(
                    x - marker_size, y, x + marker_size, y,
                    x, y - marker_size, x, y + marker_size,
                    fill='red', width=3
                )

                # 显示起点坐标文本
                start_point_text = canvas.create_text(
                    x, y - 25,
                    text=f"起点 ({x}, {y})",
                    fill='red',
                    font=('Arial', 12, 'bold')
                )

            def adjust_start_point(event):
                """调整起点位置"""
                nonlocal start_x, start_y
                start_x, start_y = event.x, event.y
                draw_start_point(start_x, start_y)
                update_coordinates(event)

                # 如果已经有选择区域，重新绘制
                if rect and end_x != 0 and end_y != 0:
                    canvas.delete(rect)
                    rect = canvas.create_rectangle(
                        start_x, start_y, end_x, end_y,
                        outline='red', width=2, fill='white', stipple='gray50'
                    )

            def on_mouse_down(event):
                nonlocal start_x, start_y, rect
                start_x, start_y = event.x, event.y
                if rect:
                    canvas.delete(rect)
                draw_start_point(start_x, start_y)
                update_coordinates(event)

            def on_mouse_move(event):
                nonlocal rect, start_x, start_y, end_x, end_y
                end_x, end_y = event.x, event.y
                if rect:
                    canvas.delete(rect)
                # 绘制选择矩形
                rect = canvas.create_rectangle(
                    start_x, start_y, end_x, end_y,
                    outline='red', width=2, fill='white', stipple='gray50'
                )
                update_coordinates(event)

            def on_mouse_up(event):
                #更新截图区域设置输入框的数值
                left = min(start_x, end_x)
                top = min(start_y, end_y)
                right = max(start_x, end_x)
                bottom = max(start_y, end_y)
                #计算区域大小
                width = right - left
                height = bottom - top

                #更新主界面的输入框
                self.coord_x.set(str(left))
                self.coord_y.set(str(top))
                self.coord_width.set(str(width))
                self.coord_height.set(str(height))



                selector.quit()

            # 绑定鼠标事件
            canvas.bind('<Button-1>', on_mouse_down)
            canvas.bind('<B1-Motion>', on_mouse_move)
            canvas.bind('<ButtonRelease-1>', on_mouse_up)
            canvas.bind('<Motion>', update_coordinates)  # 鼠标移动时更新坐标

            # 添加右键调整起点功能的提示
            canvas.create_text(
                selector.winfo_screenwidth()//2,
                50,
                text="左键拖拽选择区域，右键点击调整起点",
                fill='white',
                font=('Arial', 16, 'bold')
            )

            # 显示任务栏提示
            canvas.create_text(
                selector.winfo_screenwidth()//2,
                80,
                text="主程序已最小化到任务栏",
                fill='yellow',
                font=('Arial', 12)
            )

            # 显示坐标说明
            canvas.create_text(
                selector.winfo_screenwidth()//2,
                110,
                text="实时显示: 起点坐标 | 当前坐标 | 区域大小",
                fill='lightgreen',
                font=('Arial', 10)
            )

            # 添加起点调整功能（右键点击）
            canvas.bind('<Button-3>', adjust_start_point)  # 右键调整起点

            selector.mainloop()

            # 获取选择区域
            left = min(start_x, end_x)
            top = min(start_y, end_y)
            right = max(start_x, end_x)
            bottom = max(start_y, end_y)

            # 计算区域大小
            width = right - left
            height = bottom - top

            # 销毁选择窗口
            selector.destroy()

            if width > 0 and height > 0:
                self.root.deiconify()
                self.root.lift()  # 将窗口提到最前面
            else:
                raise Exception("未选择有效区域")



        except Exception as e:
            self.root.deiconify()
            self.root.lift()
            raise Exception(f"设置捕获区域失败: {str(e)}")


    def start_capture(self):
        #获取相关参数
        start_x = int(self.coord_x.get())
        start_y = int(self.coord_y.get())
        width = int(self.coord_width.get())
        height = int(self.coord_height.get())
        coord_x_repeat = int(self.coord_x_repeat.get())
        coord_y_repeat = int(self.coord_y_repeat.get())
        delay_var = int(self.delay_var.get())
        #最小化窗口
        self.root.iconify()
        time.sleep(0.5)  # 等待窗口最小化
        try:
            #开始循环截图
            index = 0
            for j in range(coord_y_repeat): #纵向循环
                print(f"正在处理第{j+1}行")
                for i in range(coord_x_repeat): #横向循环
                    self.tile_capture(start_x, start_y, width, height,index)
                    print(f"正在截取第{index+1}张图片")
                    #控制鼠标移动到下一个截图区域的起点
                    self.scollow_mouse(start_x, start_y, width, 0,'drag_right')
                    index += 1
                    #等待0.5秒
                    time.sleep(delay_var)
                    #控制台输出i提示
                    if i == coord_x_repeat-1: #如果是最后一行,就把地图移动回初始位置
                        for i in range(coord_x_repeat):
                            self.scollow_mouse(start_x, start_y, width, 0,'drag_left')
                        self.scollow_mouse(start_x, start_y, width, height,'drag_down')
        finally:
            # 确保窗口恢复
            self.restore_window_safely()
            messagebox.showinfo("确定", "截图完成,下一步开始合成图片")
            self.start_merge()


    def start_merge(self):
        def merge_task():
            # 获取相关参数
            coord_x_repeat = int(self.coord_x_repeat.get())
            coord_y_repeat = int(self.coord_y_repeat.get())
            width = int(self.coord_width.get())
            height = int(self.coord_height.get())
            max_merge_count = coord_x_repeat * coord_y_repeat
            # 设置进度条
            self.progress['maximum'] = max_merge_count
            self.progress['value'] = 0

            for current_merge_count in range(1, max_merge_count + 1):
                self.progress['value'] = current_merge_count
                print(f"正在合成第{current_merge_count}张图片")
                #time.sleep(0.5)  # 模拟合成图片的耗时操作
                #开始进行图片合并，图片横向纵向合并次数参照coord_x_repeat,coord_y_repeat，合成后的图片命名为merged_{timestamp}.png
                try:
                    from PIL import Image

                    # 合成图片
                    merged_width = width * coord_x_repeat
                    merged_height = height * coord_y_repeat
                    merged_image = Image.new('RGB', (merged_width, merged_height))
                    index = 0
                    for j in range(coord_y_repeat):
                        for i in range(coord_x_repeat):
                            index = j * coord_x_repeat + i
                            timestamp = datetime.now().strftime("%Y%m%d")
                            file_format = self.format_var.get().split()[0].lower()
                            filename = f"screenshot_{timestamp}_{index}.{file_format}"
                            filepath = os.path.join(self.save_path.get(), filename)
                            if os.path.exists(filepath):
                                img = Image.open(filepath)
                                merged_image.paste(img, (i * width, j * height))
                            else:
                                raise FileNotFoundError(f"未找到文件: {filepath}")
                            index += 1

                    # 保存合成后的图片
                    merged_filename = f"merged_{timestamp}.{file_format}"
                    merged_filepath = os.path.join(self.save_path.get(), merged_filename)
                    merged_image.save(merged_filepath)
                except Exception as e:
                    print(f"图片合成时出现错误: {e}")

            self.progress.stop()
            self.status_var.set("图片合成完成")
            print("图片合成完成")
            messagebox.showinfo("确定", "图片合成完成")

        # 启动线程以避免阻塞主线程
        threading.Thread(target=merge_task, daemon=True).start()


    def restore_window_safely(self):
        """安全地恢复窗口到前台"""
        def do_restore():
            try:
                # 尝试多种方法恢复窗口
                self.root.deiconify()

                # 尝试不同平台的恢复方法
                if hasattr(self.root, 'wm_attributes'):
                    self.root.wm_attributes('-topmost', 1)  # Windows/Linux
                    self.root.after(100, lambda: self.root.wm_attributes('-topmost', 0))

                self.root.lift()  # 提升到最前
                self.root.focus_force()  # 强制获得焦点

                # 更新状态
                self.status_var.set("截图完成，窗口已恢复到前台")

            except Exception as e:
                print(f"恢复窗口时出现错误: {e}")
                # 即使出错也要尝试基本的恢复
                try:
                    self.root.deiconify()
                    self.root.lift()
                except:
                    pass

        # 在主线程中执行窗口恢复
        self.root.after(100, do_restore)  # 延迟100毫秒执行

    def scollow_mouse(self, start_x, start_y, width, height,method):
        # 参数验证
        if not all(isinstance(param, (int, float)) for param in [start_x, start_y, width, height]):
            raise TypeError("所有参数必须是数字类型")
        try:
            if method == 'drag_right':
                # 控制鼠标移动到下一个截图区域的起点
                new_x = start_x + width
                new_y = start_y + height
                pyautogui.moveTo(new_x, new_y, duration=0.5)

                # 控制鼠标按住拖动到原点
                pyautogui.mouseDown(button='left')
                pyautogui.moveTo(start_x, start_y, duration=0.5)  # 拖拽到原点

            elif method == 'drag_left':
                # 鼠标移动到下一个截图区域的起点
                pyautogui.moveTo(start_x, start_y, duration=0.5)
                # 鼠标按住拖动到原点
                pyautogui.mouseDown(button='left')
                pyautogui.moveTo(start_x+width, start_y, duration=0.5)  # 拖拽到原点
            elif method == 'drag_down':
                pyautogui.moveTo(start_x, start_y + height, duration=0.5)
                pyautogui.mouseDown(button='left')
                pyautogui.moveTo(start_x, start_y, duration=1)

            time.sleep(1)
            # 释放鼠标
            pyautogui.mouseUp(button='left')
            time.sleep(1)
        except Exception as e:
            raise RuntimeError(f"鼠标操作失败: {str(e)}")

    def tile_capture(self, start_x, start_y, width, height,index):
        import tkinter as tk
        from PIL import ImageGrab
        left = start_x
        top = start_y
        right = start_x + width
        bottom = start_y + height
        if width > 0 and height > 0:
                # 使用PIL进行区域截图
                screenshot = ImageGrab.grab(bbox=(left, top, right, bottom))
                if screenshot:
                    savestatus = self.save_screenshot(screenshot,index)



    def save_screenshot(self, screenshot,index):
        """保存截图"""
        # 获取文件格式
        format_map = {"PNG (*.png)": "png", "JPEG (*.jpg)": "jpg",
                     "BMP (*.bmp)": "bmp", "TIFF (*.tiff)": "tiff"}
        file_format = format_map.get(self.format_var.get(), "png")

        # 生成文件名
        timestamp = datetime.now().strftime("%Y%m%d")
        filename = f"screenshot_{timestamp}_{index}.{file_format}"
        filepath = os.path.join(self.save_path.get(), filename)

        # 保存文件
        screenshot.save(filepath, format=file_format.upper())

        # 显示成功消息
        #success_msg = f"截图已保存到:\n{filepath}"
        #if messagebox.askyesno("成功", f"{success_msg}\n\n是否打开文件位置?"):
        #    os.startfile(os.path.dirname(filepath))

    def preview_screenshot(self):
        """预览当前屏幕"""
        try:
            screenshot = pyautogui.screenshot()
            # 创建预览窗口
            preview_window = tk.Toplevel(self.root)
            preview_window.title("屏幕预览")
            preview_window.geometry("800x600")

            # 转换为tkinter可用的图片格式
            from PIL import ImageTk
            photo = ImageTk.PhotoImage(screenshot.resize((780, 580)))

            label = ttk.Label(preview_window, image=photo)
            label.image = photo  # 保持引用
            label.pack(padx=10, pady=10)

        except Exception as e:
            messagebox.showerror("错误", f"预览失败: {str(e)}")

    def open_save_path(self):
        """打开保存路径文件夹"""
        try:
            save_path = self.save_path.get()
            if os.path.exists(save_path):
                os.startfile(save_path)
                self.status_var.set(f"已打开保存路径: {save_path}")
            else:
                # 如果路径不存在，尝试创建
                try:
                    os.makedirs(save_path, exist_ok=True)
                    os.startfile(save_path)
                    self.status_var.set(f"已创建并打开路径: {save_path}")
                except Exception as e:
                    messagebox.showerror("错误", f"无法创建或打开路径: {str(e)}")
        except Exception as e:
            messagebox.showerror("错误", f"打开保存路径失败: {str(e)}")



def main():
    root = tk.Tk()
    app = ScreenshotTool(root)

    # 设置样式
    style = ttk.Style()
    try:
        style.theme_use('vista')  # Windows主题
    except:
        style.theme_use('default')

    root.mainloop()

if __name__ == "__main__":
    main()