from main import *
import json


def test_mac():
    
    data = [[1,2],[3,4]]
    weights = [[2,0],[1,2]]
    
    assert mac(data, weights) == 13


def test_classify():
    
    assert classify(10, 5) == "A"
    assert classify(5, 10) == "B"
    assert classify(5, 5) == "UNDECIDED"
    assert classify(0.0000000001, 0) == "UNDECIDED"
    assert classify(0.000000001, 0) == "A"
    assert classify(-5, -10) == "A"


def test_get_pattern_size():
    assert get_pattern_size("size_3_1") == 3
    assert get_pattern_size("size_5_2") == 5
    assert get_pattern_size("size_13_1") == 13
    assert get_pattern_size("size_25_3") == 25


def test_validate_matrix():
    test_matrix1 = [[1,2],[3,4]]
    test_matrix2 = [[1,2],[3]]
    test_matrix3 = [[1,2],[3,4]]
    test_matrix4 = [[1,"2"],[3,4]]
    test_matrix5 = [[1,True],[3,4]]

    validate_matrix(test_matrix1, 2)

    try:
        validate_matrix(test_matrix2, 2)
        
    except ValueError:
        print("케이스 2 예외 발생")

    else:
        raise AssertionError("예외가 발생하지 않음")

    try:
        validate_matrix(test_matrix3, 3)
        
    except ValueError:
        print("케이스 3 예외 발생")

    else:
        raise AssertionError("예외가 발생하지 않음")

    try:
        validate_matrix(test_matrix4, 2)
        
    except ValueError:
        print("케이스 4 예외 발생")

    else:
        raise AssertionError("예외가 발생하지 않음")

    try:
        validate_matrix(test_matrix5, 2)
        
    except ValueError:
        print("케이스 5 예외 발생")

    else:
        raise AssertionError("예외가 발생하지 않음")

if __name__ == "__main__":

    size = int(input("size : "))
    
    data = [[1 for _ in range(size)]
            for _ in range(size)]

    weights = [[0.1 for _ in range(size)]
               for _ in range(size)]
    
    print(mac(data, weights))

    f_data = flatten(data)
    f_weights = flatten(weights)
    
    print(mac_flat(f_data, f_weights))
