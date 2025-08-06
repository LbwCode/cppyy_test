import cppyy
import os

# pip install cppyy 

#  加载包含 "你需要的" 函数头文件 
xlog_header ="/home/lbw/ce/cmake_all/python_cpp/cmake_2/xlog/xlog.h"
cppyy.include(xlog_header)


#  加载 "你需要的" 函数的具体实现的cpp
xlog_src = "/home/lbw/ce/cmake_all/python_cpp/cmake_2/xlog/xlog.cpp"
cppyy.include(xlog_src)


# 实例化XLog对象（与C++中的XLog log;等价）
log = cppyy.gbl.XLog()


print("XLog调用成功")