# CrazyClicker

#### 介绍
一个可设置点击时长、点击间隔、点击键位、点击次数的鼠标重复点击工具。

#### 软件架构



#### 安装教程

- 基于windows + python3.7.9，mac需要自己研究下打包

- 打包需要安装pyinstaller和pynput  
    `pip install -i https://pypi.tuna.tsinghua.edu.cn/simple/ "pynput<1.7.0"`  
    `pip install -i https://pypi.tuna.tsinghua.edu.cn/simple/ pyinstaller`  
    `pip install -i https://pypi.tuna.tsinghua.edu.cn/simple/ loguru`  

- 打包命令  
    `pyinstaller -F -w -i 1.ico --uac-admin CrazyClick.py`  

#### 使用说明

- 设置点击次数自己把鼠标移动到对应位置即可,其他参数都有默认值  
- 所有输入框限制了不能输入除了数字的字符  
- 参数懂得汉字的应该都看得懂了吧

#### 截图
![输入图片说明](https://foruda.gitee.com/images/1668948572088282963/e585a535_4763230.png "屏幕截图")
![输入图片说明](ttk%E7%BB%84%E4%BB%B6%E5%9B%BE.png)
