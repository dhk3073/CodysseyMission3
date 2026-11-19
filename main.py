import json


## 파일 로드
def load_data(filename="data.json"):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
            
    except FileNotFoundError:
        print("File not found")

    except json.JSONDecodeError:
        print("Invailed JSON format")
        
    return data


## 필터 선택
def select_filters(filters, key):
    size = get_pattern_size(key)
    filter_key = f"size_{size}"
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
def run_mode1(filter_a, filter_b): 
    
    data = input_matrix("mode1 패턴", 3)

    score_a = mac(data, filter_a)
    score_b = mac(data, filter_b)

    result = classify(score_a, score_b)

    print("A 점수 : ", score_a)
    print("B 점수 : ", score_b)
    print("result : ", result)


## 패턴 자동 처리
def procecss_patterns(patterns, filters):

    for key, matrix in patterns.items():
        cross_filter, x_filter = select_filters(filters, key)
        score_a = mac(matrix, cross_filter)
        score_b = mac(matrix, x_filter)
        result = classify(score_a, score_b)

        print(f"size_{key}_A : {score_a}")
        print("size_{key}_B : {scores_b}")
        print("result{key} : {result}")


        
def main():
    pass


if __name__ == "__main__":
    main()

    
