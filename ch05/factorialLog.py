import logging
logging.basicConfig(level=logging.DEBUG,
                    format='%(asctime)s - %(levelname)s - %(message)s')
logging.debug('プログラム開始')

def factorial(n): 
    logging.debug('factorial(' + str(n) + ')開始') 
    total = 1 
    for i in range(n + 1): 
        total *= i 
        logging.debug('i = ' + str(i) + ', total = ' + str(total)) 
    logging.debug('factorial(' + str(n) + ')終了') 
    return total 

print(factorial(5)) 
logging.debug('プログラム終了') 
