#include <iostream>
#include <cmath>
#include <vector>
#include <string>
#include <iomanip>
#include <algorithm>
#include <stdexcept>

using namespace std;

class BiquadraticEquation {
private:
    double a;
    double b;
    double c;
    vector<double> roots;

    double getCoefficient(int argc, char* argv[], int index, const string& prompt) {
        double coef;

        if (index < argc) {
            try {
                coef = stod(argv[index]);
                cout << prompt << ": " << coef << " (из командной строки)" << endl;
                return coef;
            } catch (const invalid_argument&) {
                cout << "Некорректное значение '" << argv[index] << "' в командной строке" << endl;
            } catch (const out_of_range&) {
                cout << "Значение вне диапазона '" << argv[index] << "' в командной строке" << endl;
            }
        }

        while (true) {
            cout << prompt << ": ";
            string input;
            getline(cin, input);

            try {
                coef = stod(input);
                return coef;
            } catch (const invalid_argument&) {
                cout << "Ошибка! Введите корректное число." << endl;
            } catch (const out_of_range&) {
                cout << "Ошибка! Число вне допустимого диапазона." << endl;
            }
        }
    }

    void solveQuadraticInX() {
        if (b == 0) {
            return;
        }
        double t = -c / b;
        if (t == 0) {
            roots.push_back(0.0);
        } else if (t > 0) {
            double root = sqrt(t);
            roots.push_back(-root);
            roots.push_back(root);
        }
    }

public:
    BiquadraticEquation() : a(0), b(0), c(0) {}

    void readCoefficients(int argc, char* argv[]) {
        a = getCoefficient(argc, argv, 1, "Введите коэффициент A");
        b = getCoefficient(argc, argv, 2, "Введите коэффициент B");
        c = getCoefficient(argc, argv, 3, "Введите коэффициент C");
    }

    void solve() {
        roots.clear();

        if (a == 0) {
            solveQuadraticInX();
            return;
        }

        double discriminant = b * b - 4 * a * c;
        cout << "\nДискриминант: D = " << discriminant << endl;

        if (discriminant < 0) {
            return;
        }

        vector<double> tRoots;
        if (discriminant == 0) {
            tRoots.push_back(-b / (2 * a));
        } else {
            double sqrtD = sqrt(discriminant);
            tRoots.push_back((-b + sqrtD) / (2 * a));
            tRoots.push_back((-b - sqrtD) / (2 * a));
        }

        cout << "Корни квадратного уравнения (t = x²): ";
        for (double t : tRoots) {
            cout << t << " ";
        }
        cout << endl;

        for (double t : tRoots) {
            if (t > 0) {
                double root = sqrt(t);
                roots.push_back(-root);
                roots.push_back(root);
            } else if (t == 0) {
                roots.push_back(0.0);
            }
        }

        sort(roots.begin(), roots.end());
    }

    void printRoots() const {
        if (roots.empty()) {
            cout << "Действительных корней нет" << endl;
        } else {
            cout << "Количество действительных корней: " << roots.size() << endl;
            cout << fixed << setprecision(6);
            for (size_t i = 0; i < roots.size(); i++) {
                cout << "x" << (i + 1) << " = " << roots[i] << endl;
            }
        }
    }
};

int main(int argc, char* argv[]) {
    cout << "Решение биквадратного уравнения ax^4 + bx^2 + c = 0" << endl;

    BiquadraticEquation equation;
    equation.readCoefficients(argc, argv);
    equation.solve();
    equation.printRoots();

    return 0;
}