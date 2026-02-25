import csv

def decompress_level1(compressed):
    dict_size = 256
    dictionary = {i: chr(i) for i in range(dict_size)}
    
    trace_data = []
    
    k = compressed.pop(0)
    w = dictionary[k]
    result = [w]
    
    for k in compressed:
        if k in dictionary:
            entry = dictionary[k]
        elif k == dict_size:
            entry = w + w[0]
        else:
            raise ValueError(f"Bad compressed k: {k}")
            
        result.append(entry)
        
        new_symbol = w + entry[0]
        dictionary[dict_size] = new_symbol
        trace_data.append([w, k, entry, dict_size, new_symbol])
        
        dict_size += 1
        w = entry

    with open('level1_dict_decompress.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["W", "k", "Output", "Index", "Symbol"])
        writer.writerows(trace_data)
        
    return "".join(result)

compressed_input = [65, 66, 82, 65, 67, 65, 68, 256, 258, 65]
text = decompress_level1(compressed_input)
print(f"Decompressed Text: {text}")