#CMakeLists.txt
#  设置:版本
cmake_minimum_required(VERSION 3.20)

# 定义 :项目名称
project(xlog)

#添加一个库(静态) SHARED
add_library(xlog SHARED xlog.cpp xlog.h)
