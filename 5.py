import cppyy

# 1. 加载动态库（替换为你的.so路径）
cppyy.load_library("/home/lbw/ce/cmake_all/python_cpp/libxlog.so") 

# 2. 加载头文件获取函数
cppyy.include("/home/lbw/ce/cmake_all/python_cpp/xlog.h")

# 3. 调用（假设库中有XLog类和其成员函数）
log = cppyy.gbl.XLog()


print("动态库调用成功")
