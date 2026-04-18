# 文件名：minicalculator.py
# 描述：一个简单的用于解方程的计算器，支持线性方程组，非线性方程

class linear_equation:
    def __init__(self, coefficients, constants):
        # coefficients 是一个二维列表，表示方程组的系数矩阵
        # constants 是一个一维列表，表示方程组的常数项
        self.coefficients = coefficients
        self.constants = constants

    def solve(self):
        # 使用高斯消元法线性方程组
        n = len(self.coefficients)
        # 构建增广矩阵
        augmented_matrix = [self.coefficients[i] + [self.constants[i]] for i in range(n)]
        # 高斯消元
        for i in range(n):
            # 寻找主元
            max_row = i
            for j in range(i + 1, n):
                if abs(augmented_matrix[j][i]) > abs(augmented_matrix[max_row][i]):
                    max_row = j
            augmented_matrix[i], augmented_matrix[max_row] = augmented_matrix[max_row], augmented_matrix[i]
            # 消元
            for j in range(i + 1, n):
                factor = augmented_matrix[j][i] / augmented_matrix[i][i]
                for k in range(i, n + 1):
                    augmented_matrix[j][k] -= factor * augmented_matrix[i][k]
        # 回代求解
        solution = [0] * n
        for i in range(n - 1, -1, -1):
            solution[i] = augmented_matrix[i][n] / augmented_matrix[i][i]
            for j in range(i - 1, -1, -1):
                augmented_matrix[j][n] -= augmented_matrix[j][i] * solution[i]
        return solution
    

class nonlinear_equation:
    def __init__(self, function, initial_guess):
        # function 是一个可调用对象，表示非线性方程
        # initial_guess 是一个数值，表示初始猜测值
        self.function = function
        self.initial_guess = initial_guess

    def solve_with_Newton(self, tolerance=1e-7, max_iterations=1000):
        # 使用牛顿法求解非线性方程
        x = self.initial_guess
        for _ in range(max_iterations):
            f_x = self.function(x)
            if abs(f_x) < tolerance:
                return x
            # 计算数值导数
            h = 1e-5
            f_prime_x = (self.function(x + h) - f_x) / h
            if f_prime_x == 0:
                raise ValueError("导数为零，无法继续迭代")
            x -= f_x / f_prime_x
        raise ValueError("未能在指定的迭代次数内找到解")
    
    def solve_with_bisection(self, a, b, tolerance=1e-7, max_iterations=1000):
        # 使用二分法求解非线性方程
        if self.function(a) * self.function(b) >= 0:
            raise ValueError("函数在区间端点处的值必须异号")
        for _ in range(max_iterations):
            c = (a + b) / 2
            f_c = self.function(c)
            if abs(f_c) < tolerance:
                return c
            if self.function(a) * f_c < 0:
                b = c
            else:
                a = c
        raise ValueError("未能在指定的迭代次数内找到解")