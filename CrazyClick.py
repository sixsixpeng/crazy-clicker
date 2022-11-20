# coding = utf-8
# File date: Hi_2022/5/30 21:54
# File_name: CrazyClick.py
from threading import Thread
from time import sleep
from tkinter import Tk, Frame, Label, Button, Entry, IntVar, Radiobutton, StringVar
import pynput


class Clicker:
    def __init__(self, width=410, height=100):
        # 根窗口
        self.master = Tk()
        self.master.title("点击器")

        # 桌面长宽
        self.win_w = self.master.winfo_screenwidth()
        self.win_h = self.master.winfo_screenheight()

        # 设置窗口位置和长宽
        self.master.geometry(f"{width}x{height}+{(self.win_w - width) // 2}+{(self.win_h - height) // 2}")
        self.master.resizable(False, False)  # 不可调整大小

        # 窗口置顶
        self.master.wm_attributes('-topmost', 1)

        # 鼠标、键盘实例化
        self.mouse: pynput.mouse.Controller = pynput.mouse.Controller()
        self.keyboard: pynput.keyboard.Controller = pynput.keyboard.Controller()

        # 循环参数，关闭窗口参考
        self.windows_open = True
        # 点击中参数
        self.clicking = False

        # 窗口关闭回调
        self.master.protocol('WM_DELETE_WINDOW', self.root_close)

        # 点击参数初始化
        self.clicks = IntVar()  # 点击次数,方便强制停止
        self.clicks.set(1)
        self.click_duration = IntVar()  # 点击持续时长
        self.click_duration.set(20)
        self.click_interval = IntVar()  # 点击间隔
        self.click_interval.set(50)
        self.click_button = StringVar()  # 鼠标默认点击按键
        self.click_button.set("left")

        # 创建上下两个frame
        self.up_fra = Frame(self.master)
        self.down_fra = Frame(self.master)
        self.up_fra.pack(fill="x", ipady=8)
        self.down_fra.pack(fill="x", ipady=8)

        # 独立线程系统热键监控F10
        listener_keyboard_thred = Thread(target=self.listener_keyboard)
        listener_keyboard_thred.setDaemon(True)
        listener_keyboard_thred.start()

        # 所有输入框校验方法
        self.entry_validate = self.master.register(Clicker.check_digit)

        # 初始化方法
        self.click_parameters()

        # 主循环
        self.master.mainloop()

    def click_parameters(self):
        # 点击次数
        click_count_label = Label(self.up_fra, text=" 次数:")
        click_count_entry = Entry(self.up_fra, textvariable=self.clicks, width=8, validate='key', vcmd=(self.entry_validate, '%P'))

        # 点击持续时长单
        single_click_duration_label = Label(self.up_fra, text="   单击持续(ms):")  # 点击持续时长文本
        single_click_duration_entry = Entry(self.up_fra, textvariable=self.click_duration, width=7, validate='key',
                                            vcmd=(self.entry_validate, '%P'))

        # 两次点击间隔时长
        between_two_clicks_label = Label(self.up_fra, text="   点击间隔(ms)：")  # 两次点击间隔时长文本
        between_two_clicks_entry = Entry(self.up_fra, textvariable=self.click_interval, width=7, validate='key', vcmd=(self.entry_validate, '%P'))

        # 鼠标键位单选
        mouse_left = Radiobutton(self.down_fra, text='左键', variable=self.click_button, value="left")
        mouse_right = Radiobutton(self.down_fra, text='右键', variable=self.click_button, value="right")
        mouse_middle = Radiobutton(self.down_fra, text='中键', variable=self.click_button, value="middle")

        # 开始停止按钮,绑定独立线程回调不阻塞主线程
        click_but = Button(self.down_fra, text="开始 / 停止 [F10]", bg="LightGreen", command=self.click_but_thred)

        # 上层放置
        click_count_label.pack(side="left", anchor="center", ipady=4)
        click_count_entry.pack(side="left", anchor="center", ipady=4)
        single_click_duration_label.pack(side="left", anchor="center", ipady=4)
        single_click_duration_entry.pack(side="left", anchor="center", ipady=4)
        between_two_clicks_label.pack(side="left", anchor="center", ipady=4)
        between_two_clicks_entry.pack(side="left", anchor="center", ipady=4)

        # 下层放置
        mouse_left.pack(side="left", anchor="center", ipady=4, padx=6)
        mouse_right.pack(side="left", anchor="center", ipady=4, padx=6)
        mouse_middle.pack(side="left", anchor="center", ipady=4, padx=6)
        click_but.pack(side="left", anchor="center", ipady=4, padx=12)

    def click_but_thred(self):
        """开始停止按钮调用，创建独立线程执行点击停止"""
        click_thred = Thread(target=self.auto_click)
        click_thred.setDaemon(True)
        click_thred.start()

    def auto_click(self):
        """
        根据指定按键进行长按或者单击双击.
        """
        if not self.clicking and self.windows_open:  # 执行点击
            if int(self.clicks.get()) == 0:
                print(f"{'-' * 20}设置点击0次不执行{'-' * 20}")
                return
            # 获取点击参数
            click_button = Clicker.check_button(self.click_button)
            click_duration = self.click_duration.get()
            click_interval = self.click_interval.get()

            self.clicking = True
            print(f"{'-' * 30}2秒后开始执行点击{'-' * 30}")
            sleep(2)

            while int(self.clicks.get()) > 0:
                self.mouse.press(click_button)  # 按下鼠标
                print(f"{'-' * 20}{self.click_button.get()}键按下--{self.clicks.get()}{'-' * 20}")
                sleep(int(click_duration) / 1000)
                self.mouse.release(click_button)  # 释放按键
                print(f"{'-' * 20}{self.click_button.get()}键释放--{self.clicks.get()}{'-' * 20}")
                sleep(click_interval / 1000)  # 休眠间隔等待下一次点击
                if int(self.clicks.get()) > 0:
                    self.clicks.set(int(self.clicks.get()) - 1)
            self.clicking = False

        elif self.clicking and self.windows_open:  # 停止点击
            self.clicking = False
            self.clicks.set(0)
            print(f"{'-' * 20}提前终止点击{'-' * 20}")

    @staticmethod
    def check_button(check_but: StringVar):
        # 确定按键转换
        if check_but.get() == "left":
            return pynput.mouse.Button.left
        elif check_but.get() == "right":
            return pynput.mouse.Button.right
        elif check_but.get() == "middle":
            return pynput.mouse.Button.middle
        else:
            return pynput.mouse.Button.left

    def listener_keyboard(self):
        def on_press(key):
            """按下按键时执行。"""
            print(f"{'-' * 20}type:{type(key)}--{key}按下{'-' * 20}")

        def on_release(key):
            """松开按键时执行。"""
            if not self.windows_open:  # 关闭窗口时停止监听
                print(f"{'-' * 20}type:{type(key)}--{key}释放{'-' * 20}")
                print(f"{'-' * 20}窗口关闭停止监控，程序将自动关闭{'-' * 20}")
                return False
            elif key == pynput.keyboard.Key.f10:  # 按下F10回调开始/停止
                print(f"{'-' * 20}type:{type(key)}--{key}释放{'-' * 20}")
                self.click_but_thred()
            else:
                print(f"{'-' * 20}type:{type(key)}--{key}释放{'-' * 20}")

        # 注册系统全局热键监控键盘，监控按下F10
        with pynput.keyboard.Listener(on_press=on_press, on_release=on_release) as listener:  # 收集事件直到发布
            listener.join()

    def root_close(self):
        """将全局键盘监控状态参数改为False,并自动点击两次shift自动结束键盘监控"""
        self.windows_open = False
        self.keyboard.press(pynput.keyboard.Key.alt)
        self.keyboard.release(pynput.keyboard.Key.alt)
        self.keyboard.press(pynput.keyboard.Key.alt)
        self.keyboard.release(pynput.keyboard.Key.alt)
        self.master.destroy()

    @staticmethod
    def check_digit(content):
        try:
            content = int(content)
        except ValueError:
            return False
        if isinstance(content, int) and content > 0:  # 判断是否十进制
            return True
        else:
            return False


if __name__ == '__main__':
    Clicker()
