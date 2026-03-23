import csv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.edge.service import Service

driver_path = r"D:\Aclass\edgedriver_win64\msedgedriver.exe"
service = Service(executable_path=driver_path)
driver = webdriver.Edge(service=service)

url = "https://www.chinamoney.com.cn/english/bdInfo/"
driver.get(url)

wait = WebDriverWait(driver, 10)

try:
    bond_select = Select(wait.until(EC.presence_of_element_located((By.ID, "Bond_Type_select"))))
    year_select = Select(wait.until(EC.presence_of_element_located((By.ID, "Issue_Year_select"))))
    bond_select.select_by_value("100001")
    year_select.select_by_value("2023")
    search_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Search')]")))
    search_btn.click()

    table = wait.until(EC.presence_of_element_located((By.TAG_NAME, "table")))
    rows = table.find_elements(By.TAG_NAME, "tr")

    if len(rows) <= 1:
        print("未找到数据行，可能页面未加载完成或表格结构不同")
    else:
        headers = []
        first_row_cells = rows[0].find_elements(By.TAG_NAME, "th")
        if not first_row_cells:
            first_row_cells = rows[0].find_elements(By.TAG_NAME, "td")
        headers = [cell.text.strip() for cell in first_row_cells]
        print("表头:", headers)

        target_cols = ['ISIN', 'Bond Code', 'Issuer', 'Bond Type', 'Issue Date', 'Latest Rating']

        col_index = {}
        for col in target_cols:
            for idx, h in enumerate(headers):
                if col.lower() in h.lower():
                    col_index[col] = idx
                    break
        if len(col_index) != len(target_cols):
            print("部分列未精确匹配，将按表格实际列顺序假设")
            for i, col in enumerate(target_cols):
                if col not in col_index and i < len(headers):
                    col_index[col] = i

        filtered_data = []
        for row in rows[1:]:
            cells = row.find_elements(By.TAG_NAME, "td")
            if len(cells) >= len(target_cols):
                bond_type = cells[col_index['Bond Type']].text.strip()
                issue_date = cells[col_index['Issue Date']].text.strip()
                if bond_type == "Treasury Bond" and issue_date.startswith("2023"):
                    row_data = {col: cells[col_index[col]].text.strip() for col in target_cols}
                    filtered_data.append(row_data)

        if filtered_data:
            with open('bonds_2023.csv', 'w', newline='', encoding='utf-8-sig') as f:
                writer = csv.DictWriter(f, fieldnames=target_cols)
                writer.writeheader()
                writer.writerows(filtered_data)
            print(f"成功保存 {len(filtered_data)} 条记录到 bonds_2023.csv")
        else:
            print("未找到符合条件的债券记录")

except Exception as e:
    print("发生错误:", e)
finally:
    driver.quit()