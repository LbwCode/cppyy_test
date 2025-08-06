# 使用下面步骤代替第一步，原因是有些cmake版本不支持（-S -B）参数
rm -r build
mkdir build
cd build
cmake ..
cd ../
# 下面一样
cmake --build build
./build/test_xlog

