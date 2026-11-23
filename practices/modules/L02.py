"""Two haplotype reference-bias benchmark, using exhaustive read matching."""
import random

def run(seed=20261122):
    rng=random.Random(seed)
    reference=''.join(rng.choice('ACGT') for _ in range(140))
    alternate=reference[:55]+'GATTACAGATTACA'+reference[55:]
    length=25
    reads=[alternate[i:i+length] for i in range(len(alternate)-length+1)]
    def mismatch(read,sequence):
        return min(sum(a!=b for a,b in zip(read,sequence[i:i+length])) for i in range(len(sequence)-length+1))
    linear=[mismatch(r,reference) for r in reads]
    graph=[min(mismatch(r,reference),mismatch(r,alternate)) for r in reads]
    junction=[i for i in range(len(reads)) if i<68 and i+length>55]
    return {'parameters':{'seed':seed,'reference_length':len(reference),'insertion_length':13,'read_length':length,'read_count':len(reads),'mismatch_threshold':1},
        'metrics':{'linear_mapped_fraction':sum(x<=1 for x in linear)/len(reads),'two_haplotype_mapped_fraction':sum(x<=1 for x in graph)/len(reads),'junction_linear_mapped_fraction':sum(linear[i]<=1 for i in junction)/len(junction),'junction_two_haplotype_mapped_fraction':sum(graph[i]<=1 for i in junction)/len(junction),'linear_mean_mismatches':sum(linear)/len(linear)},
        'checks':{'graph_contains_linear_reference':all(g<=l for g,l in zip(graph,linear)),'all_true_haplotype_reads_map':all(x==0 for x in graph),'reference_bias_detected':sum(x<=1 for x in linear)<len(reads),'junction_bias_detected':any(linear[i]>1 for i in junction)},
        'limitations':'兩條已知單倍型路徑的無錯誤合成 reads；未實作生產級圖索引、長讀長組裝、重複區分相或臨床變異判讀。參考包含真實測試單倍型，故只示範表示偏差而非泛化。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
