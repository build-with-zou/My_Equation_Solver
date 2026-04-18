# 文件名：main.py
# 描述：主程序,调用 minicalculator 模块进行计算
from minicalculator import linear_equation
from minicalculator import nonlinear_equation
def main():
    # 示例：解线性方程组
    coefficients = [[2, -1], [-1, 2]]
    constants = [1, 3]
    equation = linear_equation(coefficients, constants)
    solution = equation.solve()
    print("线性方程组的解:", solution)

    # 示例：解非线性方程
    import math
    def nonlinear_func(x):
        return math.sin(x) - 0.5
    equation = nonlinear_equation(nonlinear_func, 1.0)
    solution = equation.solve_with_Newton()
    print("非线性方程的解（牛顿法）:", solution)
    solution = equation.solve_with_bisection(0, 2)
    print("非线性方程的解（二分法）:", solution)

    
if __name__ == "__main__":
    main()