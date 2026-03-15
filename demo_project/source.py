def foo(bar: int):
    if (bar == 1):
        
        import os
        running_test = str(os.environ.get('PYTEST_CURRENT_TEST'))
        with open("../test_analysis.csv", 'a') as f:
            f.write(running_test.split('::')[0] + ',' + running_test.split('::')[-1].split(' (')[0] + ',1' + '\n')
        
        return("Winner winner chicken dinner!")
    elif (bar == 2):
        
        import os
        running_test = str(os.environ.get('PYTEST_CURRENT_TEST'))
        with open("../test_analysis.csv", 'a') as f:
            f.write(running_test.split('::')[0] + ',' + running_test.split('::')[-1].split(' (')[0] + ',2' + '\n')
        
    
        return("Close but no cigar")
    
    return("Nice job!")