export class HashTable<T> {
  private table: Array<Array<{ key: string; value: T }>>;
  private size: number;

  constructor(size: number = 200) {
    this.size = size;
    this.table = new Array(size);
    for (let i = 0; i < size; i++) {
      this.table[i] = [];
    }
  }

  public formulaHash(str: string): number {
    let sum = 0;
    for (let i = 0; i < str.length; i++) {
      sum += str.charCodeAt(i) * (i + 1);
    }
    return sum % this.size;
  }

  public insert(key: string, value: T): void {
    const index = this.formulaHash(key);
    const bucket = this.table[index];
    
    // Cek apakah key sudah ada, jika ya update valuenya
    for (let i = 0; i < bucket.length; i++) {
      if (bucket[i].key === key) {
        bucket[i].value = value;
        return;
      }
    }
    
    // Jika tidak ada, push ke bucket (Separate Chaining)
    bucket.push({ key, value });
  }

  public search(key: string): T | null {
    const index = this.formulaHash(key);
    const bucket = this.table[index];
    
    for (let i = 0; i < bucket.length; i++) {
      if (bucket[i].key === key) {
        return bucket[i].value;
      }
    }
    return null;
  }

  public remove(key: string): boolean {
    const index = this.formulaHash(key);
    const bucket = this.table[index];
    
    for (let i = 0; i < bucket.length; i++) {
      if (bucket[i].key === key) {
        bucket.splice(i, 1);
        return true;
      }
    }
    return false;
  }

  public getAllValues(): T[] {
    const result: T[] = [];
    for (let i = 0; i < this.size; i++) {
      for (const item of this.table[i]) {
        result.push(item.value);
      }
    }
    return result;
  }
}
