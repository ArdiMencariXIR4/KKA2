import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('nilai_siswa - nilai_siswa.csv')
data.info()
print(data.head())

print (data.describe())
print("rata :", data['Nilai'].mean())
print("median :", data['Nilai'].median())
print("modus :", data['Nilai'].mode()[0])

print(data.groupby('Matpel')['Nilai'].agg(['max','min']))

# Buat grafik batang
rata = data.groupby('Matpel')['Nilai'].mean()  
rata.plot(kind='bar')  
plt.title('Rata-Rata Nilai per Mata Pelajaran')  
plt.xlabel('Mata Pelajaran')  
plt.ylabel('Nilai Rata-Rata')  
plt.show()

# Buat boxplot
sns.boxplot(x='Matpel', y='Nilai', data=data)  
plt.title('Sebaran Nilai per Mata Pelajaran')  
plt.show()