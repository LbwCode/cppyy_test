# CMakeLists.txt 102

# 最低版本要求
cmake_minimum_required(VERSION 3.20)

# 当前项目名称
project(test_xlog)

#指定头文件查找路径
include_directories("../xlog")

# 指定库(当前为静态库 .a文件 )查找路径
link_directories("../xlog/build")

# 添加执行文件
add_executable(test_xlog test_xlog.cpp)

# 指定加载的库(当前test_xlog 要与 添加执行文件中的test_xlog 一样才行)
# xlog 是要跟生成静态库时 CMakeLists.txt 文件中设置add_librar添加静态库时第一个参数一致才行
target_link_libraries(test_xlog xlog)
