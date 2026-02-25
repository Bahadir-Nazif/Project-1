import csv

def compress_level1(uncompressed, dict_size_limit=4096):
    dict_size = 256
    dictionary = {chr(i): i for i in range(dict_size)}
    
    w = ""
    result_codes = []
    trace_data = []
    
    for k in uncompressed:
        wk = w + k
        if wk in dictionary:
            w = wk
        else:
            code = dictionary[w]
            result_codes.append(code)
            
            if dict_size < dict_size_limit:
                dictionary[wk] = dict_size
                trace_data.append([w, k, code, dict_size, wk])
                dict_size += 1
            w = k
            
    if w:
        result_codes.append(dictionary[w])
        trace_data.append([w, "EOF", dictionary[w], "", ""])

    with open('level1_dict_compress.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["W", "k", "Output", "Index", "Symbol"])
        writer.writerows(trace_data)
        
    return result_codes

input_text = "ABRACADABRA"
codes = compress_level1(input_text)
print(f"Compressed Codes: {codes}")