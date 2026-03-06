def total_salary(path):
    try:
        with open(path, encoding="utf-8") as f:
            salaries = []
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",")
                salaries.append(int(parts[-1]))
        if not salaries:
            return 0, 0
        total = sum(salaries)        
        average = total / len(salaries)
        return total, average
    
    except FileNotFoundError:
        print(f"Error: file '{path}' not found.")
        return None, None
    except Exception as e:
        print(f"Error reading file: {e}")
        return None, None    
    
if __name__ == "__main__":
    total, average = total_salary("salary_file.txt")
    if total is not None:
        print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")   
        