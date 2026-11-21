import json
import time
import random

## 파일 로드
def load_data(filename="data.json"):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
            
    except FileNotFoundError:
        print("File not found")
        return None

    except json.JSONDecodeError:
        print("Invailed JSON format")
        return None
        
    return data


## 행렬 검증 함수
def validate_matrix(matrix, size):
    if not isinstance(matrix, list):
        raise ValueError("행렬은 리스트여야 합니다.")
    if len(matrix) != size:
        raise ValueError("행의 개수가 일치하지 않습니다.")
    for row in matrix:
        if not isinstance(row, list):
            raise ValueError("각 행은 리스트여야 합니다.")
        if len(row) != size:
            raise ValueError("열의 개수가 일치하지 않습니다.")

    for row in matrix:
        for value in row:
            if not isinstance(value, (int, float)) or isinstance(value, bool):
                raise ValueError("각 행의 요소는 정수 또는 부동소수형이어야 합니다.")


##라벨 정규화
def normalize_label(label):
    if not isinstance(label, str):
        raise ValueError("라벨이 문자열이 아닙니다.")
    nlabel = label.strip().lower()
    if nlabel in ["cross", "+", "a"]:
        return "Cross"
    if nlabel in ["x", "b"]:
        return "X"
    if nlabel == "undecided":
        return "UNDECIDED"

    raise ValueError("알 수 없는 라벨입니다.")


## 필터 선택
def select_filters(filters, key):
    size = get_pattern_size(key)
    filter_key = f"size_{size}"

    if filter_key not in filters:
        raise ValueError(f"[{size}]는 지원하지 않는 크기입니다.")
    
    cross_filter = filters[filter_key]["cross"]
    x_filter = filters[filter_key]["x"]
    
    return cross_filter, x_filter
        
    
## 사이즈 값 추출
def get_pattern_size(key): 
    parts = key.split("_")
    return int(parts[1])


## MAC 연산 함수
def mac(data, weights):

    size = len(data) 

    if size == 0 or len(weights) != size: ## 데이터 - 필터 사이즈 불일치
        raise ValueError("검사 대상의 크기가 맞지 않습니다.")

    for i in range(size):
        if len(data[i]) != size or len(weights[i]) != size: ## 데이터가 정사각형이 아님
            raise ValueError("행렬이 정사각형이 아닙니다.")
        
    score = 0

    for i in range(len(data)):
        for j in range(len(data[i])):
            score += data[i][j] * weights[i][j] ## 데이터의 각 요소에 대해 가중치 곱연산

    return score ## 검사용 점수 반환


## matrix(데이터) 입력
def input_matrix(name, size = 3): ## 기본값 3, 그 외에 사용자가 지정한 사이즈 제작을 위한 size 변수 추가

    if type(size) is not int or size < 1: ## 예외사항 처리
        raise ValueError("잘못된 size 입니다.")
        
    matrix = []

    if "test" in name:
        for i in range(size):
            row = []
            for j in range(size):
                row.append(random.randint(0, 1))
            matrix.append(row)
                           
        return matrix

    print(f"{name} 입력")

    for i in range(size): ## 각 행에 대한 작업 제어
        while True: ## 행의 각 원소의 입력값 검사 및 행 입력
            
            row = input(f"{i+1}행: ").split()
            
            if len(row) != size:
                print(f"{size}개의 값을 입력하세요.")
                continue

            try:
                row = [float(x) for x in row] ## 리스트 컴프리헨션
            except ValueError:
                print("잘못된 입력입니다.")
                continue

            matrix.append(row)
            break
        
    return matrix


## 검사진행 및 결과 반환
def classify(score_a, score_b, epsilon=1e-9): 

    if abs(score_a - score_b) < epsilon: ## 오차값 이내의 차이
        return "UNDECIDED"

    if score_a > score_b:
        return "A"

    return "B"

## 패턴 수동 처리
def run_mode1(filter_a, filter_b, size = 3): 
    
    data = input_matrix("mode1 패턴", size)

    validate_matrix(data, size)
    validate_matrix(filter_a, size)
    validate_matrix(filter_b, size)
        
    score_a = mac(data, filter_a)
    score_b = mac(data, filter_b)
        
    result = normalize_label(classify(score_a, score_b))
    answer = normalize_label(input("검사 요소('+' or 'x')   : "))
        
    if result != answer :
        pe_result = "FAIL"
    else :
        pe_result = "PASS"

    print(f"{size}")
    print(f"Cross score : {score_a:.2f}")
    print(f"X score     : {score_b:.2f}")
    print(f"Predicted   : {result}")
    print(f"Expected    : {answer}")
    print(f"Result      : {pe_result}")


## 패턴 자동 처리
def process_patterns(patterns, filters):

    total = len(patterns)
    passed = 0
    failed = 0
    errors = 0

    results = []

    print("==============================")
    print()
    for key, pattern in patterns.items():

        result_data = {
            "key" : key,
            "status" : None,
            "predicted" : None,
            "expected" : None,
            "score_a" : None,
            "score_b" : None,
            "error" : None,
            }
        
        try:
            
            size = get_pattern_size(key)

            matrix = pattern["input"]
            answer = normalize_label(pattern["expected"])
            result_data["expected"] = answer
            
            cross_filter, x_filter = select_filters(filters, key)
            
            validate_matrix(matrix, size)
            validate_matrix(cross_filter, size)
            validate_matrix(x_filter, size)
            
            score_a = mac(matrix, cross_filter)
            result_data["score_a"] = score_a
            score_b = mac(matrix, x_filter)
            result_data["score_b"] = score_b
            
            result = normalize_label(classify(score_a, score_b))
            result_data["predicted"] = result
            
            if result != answer :
                pe_result = "FAIL"
                failed += 1
            else :
                pe_result = "PASS"
                passed += 1
                
            result_data["status"] = pe_result
            
        except (ValueError, KeyError, TypeError) as e:
            print(f"{key} : 처리 실패({e})")
            result_data["status"] = "Error"
            result_data["error"] = str(e)
            errors += 1
            results.append(result_data)
            continue
        
        print(f"{key}")
        print(f"Cross score : {score_a:.2f}")
        print(f"X score     : {score_b:.2f}")
        print(f"Predicted   : {result}")
        print(f"Expected    : {answer}")
        print(f"Result      : {pe_result}")
        print()
        results.append(result_data)

    print("==============================")
    print()
    
    print(f"TOTAL       : {total}")
    print(f"PASSED      : {passed}")
    print(f"FAILED      : {failed}")
    print(f"ERRORS      : {errors}")
    
    if passed + failed > 0:
        accuracy = ((passed) / (passed + failed)) * 100
        print(f"Accuracy    : {accuracy:.2f}%")
    else:
        print("Accuracy    : None")

    print()
    summarize_results(results)

#결과 리포트
def summarize_results(results):

    if not results:
        print("실행된 테스트가 없습니다.")
        return
    
    nonF = 1
    nonE = 1
    print("==========FAIL LIST==========")
    for result in results:
        if result["status"] == "FAIL":
            nonF = 0
            print(f"Key : {result['key']}")
            print(f"Predicted : {result['predicted']}")
            print(f"Expected : {result['expected']}")
    if nonF == 1:
        print("No FAIL's")

    print("==========Error LIST==========")
    for result in results:
        if result["status"] == "Error":
            nonE = 0
            print(f"Key : {result['key']}")
            print(f"Error : {result['error']}")
    if nonE == 1:
        print("No Error's")

    if nonF + nonE == 2:
        print("모든 테스트를 통과했습니다.")
    
## 시간 측정
def measure_mac(data, weights, repeat=1000):
    start = time.perf_counter()

    for _ in range(repeat):
        mac(data, weights)

    end = time.perf_counter()

    avg_ms = (end - start) / repeat * 1000

    return avg_ms

## 메인 함수
def main():
    data = load_data()

    if data is None:
        print("데이터를 불러오지 못했습니다.")
        return

    filters = data["filters"]
    patterns = data["patterns"]

    while True:
        print("1. 수동 입력")
        print("2. 자동 검증")
        print("3. 연산시간 검사")
        print("4. 종료")

        choice = input("선택: ").strip()

        if choice == "1":
            # 수동 입력 모드 실행
            try:
                size = int(input("크기 입력     : "))
                key = f"size_{size}"
                
                cross_filter, x_filter = select_filters(filters, key)
                run_mode1(cross_filter, x_filter, size)
                
            except ValueError as e:
                print(f"입력 오류: {e}")

        elif choice == "2":
            # 자동 검증 모드 실행
            process_patterns(patterns, filters)

        elif choice == "3":
            
            size = int(input("테스트 사이즈 입력 : "))
            
            test1 = input_matrix("test1", size)
            test2 = input_matrix("test2", size)
            
            avg_ms = measure_mac(test1, test2)

            print(f"평균 실행 시간: {avg_ms:.6f}ms")

        elif choice == "4":
            break

        else:
            print("잘못된 입력입니다.")


if __name__ == "__main__":
    main()

    
