#include <iostream>
#include <ctime>

using namespace std;

void merge(int arr[], int left, int mid, int right, long long &steps) {
    int n1 = mid - left + 1;
    int n2 = right - mid;

    int L[1000], R[1000];   // temporary arrays (basic method)

    for (int i = 0; i < n1; i++) {
        L[i] = arr[left + i];
        steps++;
    }

    for (int j = 0; j < n2; j++) {
        R[j] = arr[mid + 1 + j];
        steps++;
    }

    int i = 0, j = 0, k = left;

    while (i < n1 && j < n2) {
        steps++;
        if (L[i] <= R[j]) {
            arr[k] = L[i];
            i++;
        } else {
            arr[k] = R[j];
            j++;
        }
        steps++;
        k++;
    }

    while (i < n1) {
        arr[k] = L[i];
        i++;
        k++;
        steps++;
    }

    while (j < n2) {
        arr[k] = R[j];
        j++;
        k++;
        steps++;
    }
}

void mergeSort(int arr[], int left, int right, long long &steps) {
    if (left >= right)
        return;

    steps++;
    int mid = (left + right) / 2;

    mergeSort(arr, left, mid, steps);
    mergeSort(arr, mid + 1, right, steps);

    merge(arr, left, mid, right, steps);
}

void printArray(int arr[], int n) {
    for (int i = 0; i < n; i++)
        cout << arr[i] << " ";
    cout << endl;
}

int main() {
    int n;
    cout << "Enter number of elements: ";
    cin >> n;

    int arr[1000];   // fixed-size array (safe for labs/exams)

    cout << "Enter elements: ";
    for (int i = 0; i < n; i++)
        cin >> arr[i];

    long long steps = 0;
    clock_t start = clock();

    mergeSort(arr, 0, n - 1, steps);

    clock_t end = clock();
    double time_taken = double(end - start) / CLOCKS_PER_SEC;

    cout << "\nSorted array:\n";
    printArray(arr, n);

    cout << "\nTotal steps: " << steps << endl;
    cout << "Time taken: " << time_taken << " seconds" << endl;

    return 0;
}