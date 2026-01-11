from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome(service= Service(ChromeDriverManager().install()))

#페이지 접근
url = "https://s.tosspayments.com/BhHWX8rUTwD"
driver.get(url)
driver.implicitly_wait(3)

#메인화면 결제하기 버튼 클릭
paybtn1 = driver.find_element(By.ID, 'button-1')
paybtn1.click()
time.sleep(1)

#합계금액 결제하기 버튼 클릭
paybtn2 = driver.find_element(By.ID, 'button-5')
paybtn2.click()
time.sleep(1)

#기본정보 입력 (이름, 휴대폰번호)
name = driver.find_element(By.XPATH,'//*[@id="text-field-line-3"]')
phone = driver.find_element(By.XPATH,'//*[@id="text-field-line-4"]')
name.send_keys('황수빈')
time.sleep(1)
phone.send_keys('01065556355')
time.sleep(1)

#가상계좌 클릭
virtualAccount = driver.find_element(By.XPATH, '//*[@id="__next"]/div[1]/div/form/fieldset/p[3]/label/span/span[2]/span[1]/span')
virtualAccount.click()
time.sleep(3)

#100원 결제하기 버튼 클릭
paybtn3 = driver.find_element(By.XPATH, '//*[@id="button-5"]')
paybtn3.click()
time.sleep(3)

#환불 신한은행 선택
sinhan1 = driver.find_element(By.XPATH, '//*[@id="refund-account-form"]/div[1]/div/div/div/div/ul/div/div/ul/li[4]')
sinhan1.click()
time.sleep(3)

#예금주+계좌번호 입력하지 않고 다음 버튼 클릭
nextbtn = driver.find_element(By.XPATH, '//*[@id="button-3"]')
nextbtn.click()
time.sleep(1)

#예금주 미입력 에러메시지
depositorError = driver.find_element(By.XPATH, '//*[@id="refund-account-form"]/div[2]/small')
print(depositorError.text)
time.sleep(1)

#계좌번호 미입력 에러메시지
accountNumberError = driver.find_element(By.XPATH, '//*[@id="refund-account-form"]/div[3]/small')
print(accountNumberError.text)
time.sleep(3)

#예금주+계좌번호 입력 후 다음 버튼 클릭
depositor = driver.find_element(By.XPATH, '//*[@id="text-field-line-1"]')
depositor.send_keys('황수빈')
time.sleep(1)
accountNumber = driver.find_element(By.XPATH, '//*[@id="text-field-line-2"]')
accountNumber.send_keys('110295166926')
time.sleep(1)
nextbtn = driver.find_element(By.XPATH, '//*[@id="button-3"]')
nextbtn.click()
time.sleep(3)

#입금 신한은행 선택
iframe = driver.find_element(By.TAG_NAME, "iframe")
driver.switch_to.frame(iframe)

sinhan2 = driver.find_element(By.XPATH, '//*[@id="__next"]/div/main/section/section/ul/a[11]')
sinhan2.click()
time.sleep(1)

#현금영수증 드롭다운 선택 및 '발급안함' 선택
dropdownbtn = driver.find_element(By.XPATH, '//*[@id="radix-:r6:"]')
dropdownbtn.click()
time.sleep(1)
notIssued = driver.find_element(By.XPATH, '//*[@id="radix-:r8:"]/div/div/div/div/div/div[4]/div/div/div')
notIssued.click()
time.sleep(1)

#동의 체크하지 않고 확인 버튼 클릭
confirmedbtn1 = driver.find_element(By.XPATH, '//*[@id="__next"]/div/main/div/div[2]/form/div[2]/button')
confirmedbtn1.click()
time.sleep(3)

#약관 동의 얼럿 모달 발생 확인 및 확인 버튼 클릭
modal = driver.find_element(By.XPATH, '//div[contains(@class, "payment-gateway-cache-1frfjle")]')
print(modal.text)
time.sleep(1)
confirmedbtn2 = driver.find_element(By.CLASS_NAME, 'payment-gateway-cache-f411df')
confirmedbtn2.click()
time.sleep(1)

#약관 동의 체크박스 클릭 후 확인 버튼 클릭
agreebtn = driver.find_element(By.XPATH, '//*[@id="radix-:ra:"]')
agreebtn.click()
time.sleep(1)
confirmedbtn1.click()
time.sleep(1)

#구매 안전 서비스 이용 안하고 결제하기 클릭
paybtn = driver.find_element(By.XPATH, '//*[@id="__next"]/div/main/div/section/div[3]/span/button')
paybtn.click()
time.sleep(2)

#가상계좌 발급완료 확인
#complete = driver.find_element(By.XPATH, '//*[@id="__next"]/div[1]/div/div[1]/span')
#print(complete.text)
#time.sleep(1)
