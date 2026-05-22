# -*- coding: utf-8 -*-
"""
Created on Thu May 22 12:56:21 2025

@author: ADMIN
Điểm thi 2020-2024
"""
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

pd.set_option('display.max_colwidth',None)
pd.set_option('display.max_columns',None)

df_20_21 = pd.read_csv("c:\truong\Kì_6\du_an_CV\PT_diemThi_2020_2024\diem_thi_2020_2021.csv")
df_22 = pd.read_csv("c:\truong\Kì_6\du_an_CV\PT_diemThi_2020_2024\diem_thi_thpt_2022.csv")
df_23 = pd.read_csv("c:\truong\Kì_6\du_an_CV\PT_diemThi_2020_2024\diem_thi_thpt_2023.csv")
df_24 = pd.read_csv("c:\truong\Kì_6\du_an_CV\PT_diemThi_2020_2024\diem_thi_thpt_2024.csv")


# Chuẩn hóa tên cột cho các năm 2022–2024
def standardize_columns(df, year='unknown'):
    df.columns = [col.strip().lower().replace(' ', '_') for col in df.columns]
    df['year'] = str(year)
    if 'ma_ngoai_ngu' not in df.columns:
        df['ma_ngoai_ngu'] = 'none'
    return df[[
        'sbd', 'toan', 'ngu_van', 'ngoai_ngu', 'vat_li', 'hoa_hoc',
        'sinh_hoc', 'lich_su', 'dia_li', 'gdcd', 'ma_ngoai_ngu', 'year'
    ]]

df_22 = standardize_columns(df_22, 2022)
df_23 = standardize_columns(df_23, 2023)
df_24 = standardize_columns(df_24, 2024)

#data cleaing : làm sạch dữ liệu
#sắp xếp cột sbd theo thứ tự tăng dần ascending
print("Năm 2020_2021 cột sbd tăng dần😀")
df_20_21.sort_values(by='SBD',ascending = True).head(2)
print("Năm 2022 tăng dần😀")
df_22.sort_values(by ='sbd', ascending = True).head(2)
print("Năm 2023 tăng dần😀")
df_23.sort_values(by='sbd',ascending = True).head(2)
print("Năm 2024 tăng dần😀")
df_24.sort_values(by = 'sbd',ascending = True).head(2)
print("Transform tables :chuyển đổi bản👺 ")
#Transform tables chuyển đổi bản
df_20_21['ma_ngoai_ngu'] = 'none'#them ma ma ngoai thu vi cac ban có nen them de thong nhat du lieu
#chọn lại thứ tự cột để sử dung. Đảm bảo thứ tự cột đồng nhất giữa các năm để thuận tiện khi nối (concat) nhiều năm lại với nhau.
df_20_21 = df_20_21[['SBD','Toán','Văn','Ngoại Ngữ','Lý','Hoá','Sinh','Lịch Sử','Địa Lý','GDCD','ma_ngoai_ngu','Year']]
#đặt lại tên cho dễ nhìn và dễ lặp trình
df_20_21.columns = ['sbd','toan','ngu_van','ngoai_ngu','vat_li','hoa_hoc','sinh_hoc','lich_su','dia_li','gdcd','ma_ngoai_ngu','year']
print(df_20_21.sort_values(by = 'sbd',ascending = True).head(2))


#gợp bản của 5 năm lại cho các bản có các cột year = nhau
df_22['ma_ngoai_ngu'] = 'none'
df_22['year'] = '2022'
df_23['year'] = '2023'
df_24['year'] = '2024'

df_23.head(2)
#gộp chung 1 data all
print("gộp 1 data_all 😎")
df_data_all = (
    #gộp các bản theo thứ từ 2024 ->2020 ignore_index: Reset  lại chỉ số dòng (index) từ 0 → 1 → 2 → ... cho toàn bộ bảng gộp.
    pd.concat([df_24,df_23,df_22,df_20_21],ignore_index= True)
    )
df_data_all.info()


df_ = pd.read_csv('C:/truong/ki4/Phân tích dữ liệu 2/Đồ án/Điểm Thi 2024/Do_An_THPT_2020-2024_TranVanLuc_TranMinhDuc/diem_thi_2020_2021.csv')

#tạo mã tính và tên tính

df_code = (
    df_[['code','province']].drop_duplicates()
    )
df_code['code'] = df_code['code'].astype(str)
print(df_code.sort_values(by = 'code',ascending = True).head(5))
print("😂😂😂😂")
#map them tinh vao data
#tao function code province
def province_code(x):
    if len(str(x))== 7:
        return str(x)[:2]
df_data_all['province_code'] = df_data_all['sbd'].apply(province_code)#tachs code tu SBD hoc sinh 
#ddang input thuws 13

#input 14 ???
specific_cols = ['province_code']
# Đảm bảo kiểu dữ liệu
df_data_all['province_code'] = df_data_all['province_code'].astype(str)

df_code['code'] = df_code['code'].astype(str)
##
# Merge dữ liệu với tên tỉnh
df_data_map = pd.merge(df_data_all, df_code, left_on='province_code', right_on='code', how='left')
#input 15

df_data_map = (
    pd.merge(df_data_all,df_code,left_on='province_code',right_on = 'code',how = 'left')
    )
print(df_data_map.count())


#input16
df_data_map[df_data_map['code'] == '31'].head(2)

df_data_map['year'] = df_data_map['year'].astype(str)
print(df_data_map['year'].unique())
#input18
data= df_data_map
#tinh toan so luong thi sinh moi nam
students_per_year = data['year'].value_counts().sort_index()
#tinh ti le tang truog 
growth_rate = students_per_year.pct_change()*100
#tao dataframe để hiển thị kết quả
students_growth_df = pd.DataFrame(
    {
     'Số lượng thí sinh' : students_per_year,
     'Tỷ lệ tăng trưởng (%)': growth_rate
     }
    ).reset_index().rename(columns = {'index':'year'})
#vẽ biểu đồ
print("vẽ biểu đồ 😋😋")
fig, ax = plt.subplots(2,1,figsize=(6,6))
#ve so luong thi sinh

ax[0].bar(students_growth_df['year'], students_growth_df['Số lượng thí sinh'],color='cornflowerblue')
ax[0].set_xlabel('year')
ax[0].set_ylabel('số lượng thí sinh')
ax[0].set_title('Số lượng thí sinh qua các năm')
ax[0].grid(False)
#vẽ tỉ lệ tăng trưởng 

ax[1].bar(students_growth_df['year'], students_growth_df['Tỷ lệ tăng trưởng (%)'],color='orange')
ax[1].set_xlabel('year')
ax[1].set_ylabel('Tỷ lệ tăng trưởng (%)')
ax[1].set_title('Tỷ lệ tăng trưởng qua các năm')
ax[1].grid(False)

plt.tight_layout()
plt.show()
### input 19
from scipy.interpolate import make_interp_spline

data = df_data_map
#chuyen doi cot 'year' sang dang so
data['year'] = pd.to_numeric(data['year'])
x_year =[2020,2021,2022,2023,2024]

#định nghĩa các môn học và tiêu đề
subjects = ['toan','ngu_van','ngoai_ngu','vat_li','hoa_hoc','sinh_hoc','lich_su','dia_li']
titles  =['Toán','Ngữ văn','Ngoại ngữ','Lý','Hóa','Sinh','Sử','Địa']
#tính toán điểm TB cua các môn hoc qua từng năm
mean_scores_by_year = data.groupby('year')[subjects].mean().reset_index()

    
# Xử lý NaN: điền giá trị trước đó hoặc sau đó
mean_scores_by_year = mean_scores_by_year.fillna(method='ffill').fillna(method='bfill')

#vex biểu đồ đường cho từng môn với các đường kẽ mềm mại hơn
plt.figure(figsize=(10,6))

for subject in subjects:
    x = mean_scores_by_year['year']
    y = mean_scores_by_year[subject]
    
   
   
    #taoj cac diem x moi de lam min duong
    x_new = np.linspace(x.min(),x.max(),300)
    #tao spline de lam min duong
    spl = make_interp_spline(x,y,k=2)
    y_smooth = spl(x_new)
    
    plt.plot(x_new,y_smooth,label=subject,linewidth=2.5,alpha = 1)

plt.title('Điểm trung bình các môn qua từng năm')
plt.xlabel('Năm')
plt.ylabel('Điểm trung bình')
plt.xticks(x_year)
plt.legend(loc='upper right',bbox_to_anchor =( 1.3,1))
#co ke
plt.grid(True)
plt.tight_layout()
plt.show()

#input 20

data= df_data_map
#chuyển đổi cột 'year' sang dang số
data['year'] = pd.to_numeric(data['year'])
#loc duwx lieeuj cho 4 namw gaanf day
recent_years = data[data['year'].isin(data['year'].unique()[-5:])]

#tạo histogram cho điểm toan,ngu_van trong 4 năm gần đây
fig,axes = plt.subplots(5,8,figsize  = (20,8),sharex = True)

#Định nghĩa các môn học và tiêu đề
subjects = ['toan','ngu_van','ngoai_ngu','vat_li','hoa_hoc','sinh_hoc','lich_su','dia_li']
titles  =['Toán','Ngữ văn','Ngoại ngữ','Lý','Hóa','Sinh','Sử','Địa']
colors = ['tomato','lightskyblue','orange','steelblue','cornflowerblue','olive','lavender','silver']

#cac năm gần đây được xắp xếp tăng dần
recent_years_sorted = sorted(recent_years['year'].unique())
#ve histogram cho tung nam va tung mon hoc
for i, year in enumerate(recent_years_sorted):
    for j, (subject,color) in enumerate(zip(subjects,colors)):
        sns.histplot(recent_years[recent_years['year'] == year][subject],bins = 20,kde=False,ax = axes[i,j],edgecolor = 'black',color = color)
        axes[i,j].set_title(f'{titles[j]}{year}')
        axes[i,j].set_xlabel(f'Điểm {titles[j]}')
        axes[i,j].set_ylabel('#')
plt.tight_layout()
plt.show()

#input 21 diem toan
data= df_data_map
#chuyển đổi cột 'year' sang dang số
data['year'] = pd.to_numeric(data['year'])
#loc duwx lieeuj cho 4 namw gaanf day
recent_years = data[data['year'].isin(data['year'].unique()[-5:])]
socre = list(range(0,11,1))

#tạo histogram cho điểm toan trong 5 năm gần đây,xap sep theo dang 1 cot voi 5 hang
fig,axes = plt.subplots(5,1,figsize  = (8,8),sharex = True)
#cac năm gần đây được xắp xếp tăng dần
recent_years_sorted = sorted(recent_years['year'].unique())
#ve histogram cho tung nam va tung mon hoc
for i, year in enumerate(recent_years_sorted):
    sns.histplot(recent_years[recent_years['year'] == year]['toan'],bins = 20,kde=False,ax = axes[i],edgecolor = 'black',color = 'tomato')
    axes[i].set_title(f'{year}')
    axes[i].set_xlabel('Điểm toán')
    axes[i].set_ylabel('Số lượng')
    #😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎
    #tính toán các thông tin thống kê
    year_data = recent_years[recent_years['year'] == year]['toan'].dropna()
    mean = year_data.mean()
    median = year_data.median()
    std_dev = year_data.std()
    #p25 = year
    p70 = year_data.quantile(0.70)
    p80 = year_data.quantile(0.80)
    p90 = year_data.quantile(0.90)
    p93 = year_data.quantile(0.93)
    p95 = year_data.quantile(0.95)
    p97 = year_data.quantile(0.97)
    p99 = year_data.quantile(0.99)
    
    #Hieenr thi thông tin thống kê trên biể đồ
    textstr = (f'Mean: {mean:.2f}\nMedian: {median:.2f}\nSTD: {std_dev:.2f}\n'
               f'P70: {p70:.2f}\nP80:{p80:.2f}\n'
               f'P90: {p90:.2f}\nP93:{p93:.2f}\nP95:{p95:.2f}\nP97:{p97:.2f}\nP99: {p99:.2f}')
    props = dict(boxstyle = 'round',facecolor = 'wheat',alpha=0.5)
    axes[i].text(1.05,0.5,textstr,transform=axes[i].transAxes,fontsize=7.5,
                 verticalalignment='center',horizontalalignment='left',bbox = props)

plt.xticks(socre)    
plt.tight_layout()
plt.show()

#input 22 diem vawn 🤗
data= df_data_map
sub = 'ngu_van'
#chuyển đổi cột 'year' sang dang số
data['year'] = pd.to_numeric(data['year'])
#loc duwx lieeuj cho 4 namw gaanf day
recent_years = data[data['year'].isin(data['year'].unique()[-5:])]
socre = list(range(0,11,1))

#tạo histogram cho điểm toan trong 5 năm gần đây,xap sep theo dang 1 cot voi 5 hang
fig,axes = plt.subplots(5,1,figsize  = (8,8),sharex = True)
#cac năm gần đây được xắp xếp tăng dần
recent_years_sorted = sorted(recent_years['year'].unique())
#ve histogram cho tung nam va tung mon hoc
for i, year in enumerate(recent_years_sorted):
    sns.histplot(recent_years[recent_years['year'] == year][sub],bins = 20,kde=False,ax = axes[i],edgecolor = 'black',color = 'lightskyblue')
    axes[i].set_title(f'{year}')
    axes[i].set_xlabel(f'Điểm {sub}')
    axes[i].set_ylabel('Số lượng')
    
    #tính toán các thông tin thống kê
    year_data = recent_years[recent_years['year'] == year][sub].dropna()
    mean = year_data.mean()
    median = year_data.median()
    std_dev = year_data.std()
    #p25 = year
    p70 = year_data.quantile(0.70)
    p80 = year_data.quantile(0.80)
    p90 = year_data.quantile(0.90)
    p93 = year_data.quantile(0.93)
    p95 = year_data.quantile(0.95)
    p97 = year_data.quantile(0.97)
    p99 = year_data.quantile(0.99)
    
    #Hieenr thi thông tin thống kê trên biể đồ
    textstr = (f'Mean: {mean:.2f}\nMedian: {median:.2f}\nSTD: {std_dev:.2f}\n'
               f'P70: {p70:.2f}\nP80:{p80:.2f}\n'
               f'P90: {p90:.2f}\nP93:{p93:.2f}\nP95: {p95:.2f}\nP97: {p97:.2f}\nP99: {p99:.2f}')
    props = dict(boxstyle = 'round',facecolor = 'wheat',alpha=0.5)
    axes[i].text(1.05,0.5,textstr,transform=axes[i].transAxes,fontsize=7.5,
                 verticalalignment='center',horizontalalignment='left',bbox = props)

plt.xticks(socre)    
plt.tight_layout()
plt.show()

#input 23 Ngoai ngu 🤗
data= df_data_map
sub = 'ngoai_ngu'
#chuyển đổi cột 'year' sang dang số
data['year'] = pd.to_numeric(data['year'])
#loc duwx lieeuj cho 4 namw gaanf day
recent_years = data[data['year'].isin(data['year'].unique()[-5:])]
socre = list(range(0,11,1))

#tạo histogram cho điểm toan trong 5 năm gần đây,xap sep theo dang 1 cot voi 5 hang
fig,axes = plt.subplots(5,1,figsize  = (8,8),sharex = True)
#cac năm gần đây được xắp xếp tăng dần
recent_years_sorted = sorted(recent_years['year'].unique())
#ve histogram cho tung nam va tung mon hoc
for i, year in enumerate(recent_years_sorted):
    sns.histplot(recent_years[recent_years['year'] == year][sub],bins = 20,kde=False,ax = axes[i],edgecolor = 'black',color = 'orange')
    axes[i].set_title(f'{year}')
    axes[i].set_xlabel(f'Điểm {sub}')
    axes[i].set_ylabel('Số lượng')
    
    #tính toán các thông tin thống kê
    year_data = recent_years[recent_years['year'] == year][sub].dropna()
    mean = year_data.mean()
    median = year_data.median()
    std_dev = year_data.std()
    #p25 = year
    p70 = year_data.quantile(0.70)
    p80 = year_data.quantile(0.80)
    p90 = year_data.quantile(0.90)
    p93 = year_data.quantile(0.93)
    p95 = year_data.quantile(0.95)
    p97 = year_data.quantile(0.97)
    p99 = year_data.quantile(0.99)
    
    #Hieenr thi thông tin thống kê trên biể đồ
    textstr = (f'Mean: {mean:.2f}\nMedian: {median:.2f}\nSTD: {std_dev:.2f}\n'
               f'P70: {p70:.2f}\nP80:{p80:.2f}\n'
               f'P90: {p90:.2f}\nP93:{p93:.2f}\nP95: {p95:.2f}\nP97: {p97:.2f}\nP99: {p99:.2f}')
    props = dict(boxstyle = 'round',facecolor = 'wheat',alpha=0.5)
    axes[i].text(1.05,0.5,textstr,transform=axes[i].transAxes,fontsize=7.5,
                 verticalalignment='center',horizontalalignment='left',bbox = props)

plt.xticks(socre)    
plt.tight_layout()
plt.show()
#input 23 Vat ly 🤗😎😎😎😎😎😎😎
data= df_data_map
sub = 'vat_li'
#chuyển đổi cột 'year' sang dang số
data['year'] = pd.to_numeric(data['year'])
#loc duwx lieeuj cho 4 namw gaanf day
recent_years = data[data['year'].isin(data['year'].unique()[-5:])]
socre = list(range(0,11,1))

#tạo histogram cho điểm toan trong 5 năm gần đây,xap sep theo dang 1 cot voi 5 hang
fig,axes = plt.subplots(5,1,figsize  = (8,8),sharex = True)
#cac năm gần đây được xắp xếp tăng dần
recent_years_sorted = sorted(recent_years['year'].unique())
#ve histogram cho tung nam va tung mon hoc
for i, year in enumerate(recent_years_sorted):
    sns.histplot(recent_years[recent_years['year'] == year][sub],bins = 20,kde=False,ax = axes[i],edgecolor = 'black',color = 'steelblue')
    axes[i].set_title(f'{year}')
    axes[i].set_xlabel(f'Điểm {sub}')
    axes[i].set_ylabel('Số lượng')
    
    #tính toán các thông tin thống kê
    year_data = recent_years[recent_years['year'] == year][sub].dropna()
    mean = year_data.mean()
    median = year_data.median()
    std_dev = year_data.std()
    #p25 = year
    p70 = year_data.quantile(0.70)
    p80 = year_data.quantile(0.80)
    p90 = year_data.quantile(0.90)
    p93 = year_data.quantile(0.93)
    p95 = year_data.quantile(0.95)
    p97 = year_data.quantile(0.97)
    p99 = year_data.quantile(0.99)
    
    #Hieenr thi thông tin thống kê trên biể đồ
    textstr = (f'Mean: {mean:.2f}\nMedian: {median:.2f}\nSTD: {std_dev:.2f}\n'
               f'P70: {p70:.2f}\nP80:{p80:.2f}\n'
               f'P90: {p90:.2f}\nP93:{p93:.2f}\nP95: {p95:.2f}\nP97: {p97:.2f}\nP99: {p99:.2f}')
    props = dict(boxstyle = 'round',facecolor = 'wheat',alpha=0.5)
    axes[i].text(1.05,0.5,textstr,transform=axes[i].transAxes,fontsize=7.5,
                 verticalalignment='center',horizontalalignment='left',bbox = props)

plt.xticks(socre)    
plt.tight_layout()
plt.show()
#input 24 Hoa hoc 🤗🤗😎😎😎😎😎😎😎
data= df_data_map
sub = 'hoa_hoc'
#chuyển đổi cột 'year' sang dang số
data['year'] = pd.to_numeric(data['year'])
#loc duwx lieeuj cho 4 namw gaanf day
recent_years = data[data['year'].isin(data['year'].unique()[-5:])]
socre = list(range(0,11,1))

#tạo histogram cho điểm toan trong 5 năm gần đây,xap sep theo dang 1 cot voi 5 hang
fig,axes = plt.subplots(5,1,figsize  = (8,8),sharex = True)
#cac năm gần đây được xắp xếp tăng dần
recent_years_sorted = sorted(recent_years['year'].unique())
#ve histogram cho tung nam va tung mon hoc
for i, year in enumerate(recent_years_sorted):
    sns.histplot(recent_years[recent_years['year'] == year][sub],bins = 20,kde=False,ax = axes[i],edgecolor = 'black',color = 'cornflowerblue')
    axes[i].set_title(f'{year}')
    axes[i].set_xlabel(f'Điểm {sub}')
    axes[i].set_ylabel('Số lượng')
    
    #tính toán các thông tin thống kê
    year_data = recent_years[recent_years['year'] == year][sub].dropna()
    mean = year_data.mean()
    median = year_data.median()
    std_dev = year_data.std()
    #p25 = year
    p70 = year_data.quantile(0.70)
    p80 = year_data.quantile(0.80)
    p90 = year_data.quantile(0.90)
    p93 = year_data.quantile(0.93)
    p95 = year_data.quantile(0.95)
    p97 = year_data.quantile(0.97)
    p99 = year_data.quantile(0.99)
    
    #Hieenr thi thông tin thống kê trên biể đồ
    textstr = (f'Mean: {mean:.2f}\nMedian: {median:.2f}\nSTD: {std_dev:.2f}\n'
               f'P70: {p70:.2f}\nP80:{p80:.2f}\n'
               f'P90: {p90:.2f}\nP93:{p93:.2f}\nP95: {p95:.2f}\nP97: {p97:.2f}\nP99: {p99:.2f}')
    props = dict(boxstyle = 'round',facecolor = 'wheat',alpha=0.5)
    axes[i].text(1.05,0.5,textstr,transform=axes[i].transAxes,fontsize=7.5,
                 verticalalignment='center',horizontalalignment='left',bbox = props)

plt.xticks(socre)    
plt.tight_layout()
plt.show()
#input 24 Sinh hoc 🤗🤗😎😎😎😎😎😎😎
data= df_data_map
sub = 'sinh_hoc'
#chuyển đổi cột 'year' sang dang số
data['year'] = pd.to_numeric(data['year'])
#loc duwx lieeuj cho 4 namw gaanf day
recent_years = data[data['year'].isin(data['year'].unique()[-5:])]
socre = list(range(0,11,1))

#tạo histogram cho điểm toan trong 5 năm gần đây,xap sep theo dang 1 cot voi 5 hang
fig,axes = plt.subplots(5,1,figsize  = (8,8),sharex = True)
#cac năm gần đây được xắp xếp tăng dần
recent_years_sorted = sorted(recent_years['year'].unique())
#ve histogram cho tung nam va tung mon hoc
for i, year in enumerate(recent_years_sorted):
    sns.histplot(recent_years[recent_years['year'] == year][sub],bins = 20,kde=False,ax = axes[i],edgecolor = 'black',color = 'olive')
    axes[i].set_title(f'{year}')
    axes[i].set_xlabel(f'Điểm {sub}')
    axes[i].set_ylabel('Số lượng')
    
    #tính toán các thông tin thống kê
    year_data = recent_years[recent_years['year'] == year][sub].dropna()
    mean = year_data.mean()
    median = year_data.median()
    std_dev = year_data.std()
    #p25 = year
    p70 = year_data.quantile(0.70)
    p80 = year_data.quantile(0.80)
    p90 = year_data.quantile(0.90)
    p93 = year_data.quantile(0.93)
    p95 = year_data.quantile(0.95)
    p97 = year_data.quantile(0.97)
    p99 = year_data.quantile(0.99)
    
    #Hieenr thi thông tin thống kê trên biể đồ
    textstr = (f'Mean: {mean:.2f}\nMedian: {median:.2f}\nSTD: {std_dev:.2f}\n'
               f'P70: {p70:.2f}\nP80:{p80:.2f}\n'
               f'P90: {p90:.2f}\nP93:{p93:.2f}\nP95: {p95:.2f}\nP97: {p97:.2f}\nP99: {p99:.2f}')
    props = dict(boxstyle = 'round',facecolor = 'wheat',alpha=0.5)
    axes[i].text(1.05,0.5,textstr,transform=axes[i].transAxes,fontsize=7.5,
                 verticalalignment='center',horizontalalignment='left',bbox = props)

plt.xticks(socre)    
plt.tight_layout()
plt.show()
#input 24 Lich su 🤗🤗😎😎😎😎😎😎😎
data= df_data_map
sub = 'lich_su'
#chuyển đổi cột 'year' sang dang số
data['year'] = pd.to_numeric(data['year'])
#loc duwx lieeuj cho 4 namw gaanf day
recent_years = data[data['year'].isin(data['year'].unique()[-5:])]
socre = list(range(0,11,1))

#tạo histogram cho điểm toan trong 5 năm gần đây,xap sep theo dang 1 cot voi 5 hang
fig,axes = plt.subplots(5,1,figsize  = (8,8),sharex = True)
#cac năm gần đây được xắp xếp tăng dần
recent_years_sorted = sorted(recent_years['year'].unique())
#ve histogram cho tung nam va tung mon hoc
for i, year in enumerate(recent_years_sorted):
    sns.histplot(recent_years[recent_years['year'] == year][sub],bins = 20,kde=False,ax = axes[i],edgecolor = 'black',color = 'lavender')
    axes[i].set_title(f'{year}')
    axes[i].set_xlabel(f'Điểm {sub}')
    axes[i].set_ylabel('Số lượng')
    
    #tính toán các thông tin thống kê
    year_data = recent_years[recent_years['year'] == year][sub].dropna()
    mean = year_data.mean()
    median = year_data.median()
    std_dev = year_data.std()
    #p25 = year
    p70 = year_data.quantile(0.70)
    p80 = year_data.quantile(0.80)
    p90 = year_data.quantile(0.90)
    p93 = year_data.quantile(0.93)
    p95 = year_data.quantile(0.95)
    p97 = year_data.quantile(0.97)
    p99 = year_data.quantile(0.99)
    
    #Hieenr thi thông tin thống kê trên biể đồ
    textstr = (f'Mean: {mean:.2f}\nMedian: {median:.2f}\nSTD: {std_dev:.2f}\n'
               f'P70: {p70:.2f}\nP80:{p80:.2f}\n'
               f'P90: {p90:.2f}\nP93:{p93:.2f}\nP95: {p95:.2f}\nP97: {p97:.2f}\nP99: {p99:.2f}')
    props = dict(boxstyle = 'round',facecolor = 'wheat',alpha=0.5)
    axes[i].text(1.05,0.5,textstr,transform=axes[i].transAxes,fontsize=7.5,
                 verticalalignment='center',horizontalalignment='left',bbox = props)

plt.xticks(socre)    
plt.tight_layout()
plt.show()
#input 24 dia_li 🤗🤗😎😎😎😎😎😎😎
data= df_data_map
sub = 'dia_li'
#chuyển đổi cột 'year' sang dang số
data['year'] = pd.to_numeric(data['year'])
#loc duwx lieeuj cho 4 namw gaanf day
recent_years = data[data['year'].isin(data['year'].unique()[-5:])]
socre = list(range(0,11,1))

#tạo histogram cho điểm toan trong 5 năm gần đây,xap sep theo dang 1 cot voi 5 hang
fig,axes = plt.subplots(5,1,figsize  = (8,8),sharex = True)
#cac năm gần đây được xắp xếp tăng dần
recent_years_sorted = sorted(recent_years['year'].unique())
#ve histogram cho tung nam va tung mon hoc
for i, year in enumerate(recent_years_sorted):
    sns.histplot(recent_years[recent_years['year'] == year][sub],bins = 20,kde=False,ax = axes[i],edgecolor = 'black',color = 'silver')
    axes[i].set_title(f'{year}')
    axes[i].set_xlabel(f'Điểm {sub}')
    axes[i].set_ylabel('Số lượng')
    
    #tính toán các thông tin thống kê
    year_data = recent_years[recent_years['year'] == year][sub].dropna()
    mean = year_data.mean()
    median = year_data.median()
    std_dev = year_data.std()
    #p25 = year
    p70 = year_data.quantile(0.70)
    p80 = year_data.quantile(0.80)
    p90 = year_data.quantile(0.90)
    p93 = year_data.quantile(0.93)
    p95 = year_data.quantile(0.95)
    p97 = year_data.quantile(0.97)
    p99 = year_data.quantile(0.99)
    
    #Hieenr thi thông tin thống kê trên biể đồ
    textstr = (f'Mean: {mean:.2f}\nMedian: {median:.2f}\nSTD: {std_dev:.2f}\n'
               f'P70: {p70:.2f}\nP80:{p80:.2f}\n'
               f'P90: {p90:.2f}\nP93:{p93:.2f}\nP95: {p95:.2f}\nP97: {p97:.2f}\nP99: {p99:.2f}')
    props = dict(boxstyle = 'round',facecolor = 'wheat',alpha=0.5)
    axes[i].text(1.05,0.5,textstr,transform=axes[i].transAxes,fontsize=7.5,
                 verticalalignment='center',horizontalalignment='left',bbox = props)

plt.xticks(socre)    
plt.tight_layout()
plt.show()

#input25 
sampled_data = df_data_map.sample(frac = 0.3,random_state = 1)
sampled_data.info()

#inpu26
#loc du lieu tu cac nam 2021 den 2024
df_filtered = sampled_data[sampled_data['year'].isin([2021,2022,2023,2024])]
#cac mon hoc can phan tich
subjects = ['toan','ngu_van','ngoai_ngu','vat_li','hoa_hoc','sinh_hoc','lich_su','dia_li']
colors = ['steelblue','olive','orange','tomato']
#vẽ histogram cho tung mon hoc
for subject in subjects:
    plt.figure(figsize=(10,3))
    for year,color in zip([2021,2022,2023,2024],colors):
        data = df_filtered[df_filtered['year'] == year][subject].dropna()
        sns.kdeplot(data,label = f'Năm{year}',color=color,bw_adjust = 2)
    plt.title(f'phân bổ điểm {subject} từ 2021 đến 2024')
    plt.xlabel('Điểm số')
    plt.ylabel('Mật độ')
    plt.legend(title  = 'Năm')
    plt.grid(True)
    plt.show()
#input 27😪😪😪😪😪😪
#tạo cột tổng điểm cho từng tổ hợp môn
df_filtered['A'] = df_filtered['toan'] + df_filtered['vat_li'] + df_filtered['hoa_hoc']
df_filtered['A1'] = df_filtered['toan'] + df_filtered['vat_li'] + df_filtered['ngoai_ngu']
df_filtered['B'] = df_filtered['toan'] + df_filtered['hoa_hoc'] + df_filtered['sinh_hoc']
df_filtered['C'] = df_filtered['ngu_van'] + df_filtered['lich_su'] + df_filtered['dia_li']
df_filtered['D'] = df_filtered['toan'] + df_filtered['ngoai_ngu'] + df_filtered['ngu_van']
#các tổ hợp môn cần phân tích
combinations = ['A','A1','B','C','D']

#Thiết lập các cài đặt cho biểu đồ
color = ['steelblue','olive','orange','tomato']
#Vẽ histogram cho từng tổ hợp môn
for combo in combinations:
    plt.figure(figsize=(10,3))
    for year,color in zip([2021,2022,2023,2024],colors):
        data = df_filtered[df_filtered['year']==year][combo].dropna()
        sns.kdeplot(data,label = f'Năm{year}',color=color,bw_adjust = 2)
    
    plt.title(f'phân bổ điểm tổ hợp {combo} từ 2021 đến 2024')
    plt.xlabel('Tổng điểm')
    plt.ylabel('Mật độ')
    plt.legend(title  = 'Năm')
    plt.grid(True)
    plt.show()
#input28: group A😪😪😪😪😪😪😪😪😪😴
#tạo cột tổng điểm cho từng tổng hợp môn
df_data_map['A'] = df_data_map['toan'] + df_data_map['vat_li'] + df_data_map['hoa_hoc']
df_data_map['A1'] = df_data_map['toan'] + df_data_map['vat_li'] + df_data_map['ngoai_ngu']
df_data_map['B'] = df_data_map['toan'] + df_data_map['hoa_hoc'] + df_data_map['sinh_hoc']
df_data_map['C'] = df_data_map['ngu_van'] + df_data_map['lich_su'] + df_data_map['dia_li']
df_data_map['D'] = df_data_map['toan'] + df_data_map['ngoai_ngu'] + df_data_map['ngu_van']


data = df_data_map
#################################
sub = 'A'
#chuyeenr ddooir cột 'year'sang dang so
data['year'] = pd.to_numeric(data['year'])
#loc du lieu tu cac nam 2021 den 2024
recent_years = data[data['year'].isin([2022,2023,2024])]        
socre = list(range(0,30,1))
#tạo histogram cho điểm 'toán'trng 5 năm sắp xếp theo dạng 1 cột với 5 hàng

fig,axes = plt.subplots(3,1,figsize = (8,5),sharex = True)
#cacs năm gần đây,được sắp xếp theo thứ tự tăng dần
recent_years_sorted = sorted(recent_years['year'].unique())
#vẽ histogram cho từng năm và hiển thị các thông tin thống kê
for i, year in enumerate(recent_years_sorted):
    sns.histplot(recent_years[recent_years['year'] == year][sub],bins = 30,kde=False,ax = axes[i],edgecolor = 'black',color = 'tomato')
    axes[i].set_title(f'{year}')
    axes[i].set_xlabel(f'Điểm {sub}')
    axes[i].set_ylabel('Số lượng')
    
    #tính toán các thông tin thống kê
    year_data = recent_years[recent_years['year'] == year][sub].dropna()
    mean = year_data.mean()
    median = year_data.median()
    std_dev = year_data.std()
    #p25 = year
    p70 = year_data.quantile(0.70)
    p80 = year_data.quantile(0.80)
    p90 = year_data.quantile(0.90)
    p93 = year_data.quantile(0.93)
    p95 = year_data.quantile(0.95)
    p97 = year_data.quantile(0.97)
    p99 = year_data.quantile(0.99)
    
    #Hieenr thi thông tin thống kê trên biể đồ
    textstr = (f'Mean: {mean:.2f}\nMedian: {median:.2f}\nSTD: {std_dev:.2f}\n'
               f'P70: {p70:.2f}\nP80:{p80:.2f}\n'
               f'P90: {p90:.2f}\nP93:{p93:.2f}\nP95: {p95:.2f}\nP97: {p97:.2f}\nP99: {p99:.2f}')
    props = dict(boxstyle = 'round',facecolor = 'wheat',alpha=0.5)
    axes[i].text(1.05,0.5,textstr,transform=axes[i].transAxes,fontsize=7.5,
                 verticalalignment='center',horizontalalignment='left',bbox = props)

plt.xticks(socre)    
plt.tight_layout()
plt.show()
#input29 😴😴😴😴😴😴😴😴
#ước lươnhj
from scipy import stats
#lựa chọn tôt hợp môn cần phân tích,ví dụ : A
combo = 'A'

#chia khung điểm từ 20 đến 30, mỗi khoảng 1 điểm
bins = np.arange(21,31,0.5)
#locj dữ liệu cho các năm 2023 và 2024
df_2023 = df_data_map[df_data_map['year']==2023]
df_2024 = df_data_map[df_data_map['year']==2024]
#tao bang điểm số lượng học sinh trong mỗi khung điểm cho từng năm
df_2023['bins'] = pd.cut(df_2023[combo],bins)
df_2024['bins'] = pd.cut(df_2024[combo],bins)


count_2023 = df_2023['bins'].value_counts().sort_index()
count_2024 = df_2024['bins'].value_counts().sort_index()
#tính toán sự chenh lệch trung bình số học sinh và khoảng tin cậy
mean_diff = count_2024.mean() - count_2023.mean()
std_diff = np.sqrt(count_2024.var() + count_2023.var())
confidence_interval = stats.norm.interval(0.95,loc = mean_diff,scale = std_diff / np.sqrt(len(count_2023)))
#hieenr thij keets qua
print("sự chênh lệch trung bình số học sinh: ",mean_diff)
print("Khoảng tin cậy 95% cho sự chênh lệch trung bình: ",confidence_interval)
#vẽ biểu đò so sánh số lượng học sinh trong mỗi khung điểm cho 2 năm
plt.figure(figsize=(10,4))
plt.bar(count_2023.index.astype(str),count_2023.values,width = 0.6,label = '2023',align='center',alpha = 0.5,color = 'lightskyblue')
plt.bar(count_2024.index.astype(str),count_2024.values,width = 0.6,label = '2024',align='edge',alpha = 0.5,color = 'tomato')
plt.xlabel('khung điểm')
plt.ylabel('số lượng học sinh')
plt.title(f'so sánh số lượng học sinh trong các khung điểm tổ hợp {combo} giữa năm 2023 và 2024')
plt.xticks(rotation = 'vertical')
plt.legend()
plt.show()
#input 30 group B 😚😚😚😚😚
sub = 'B'
#tạo histogram cho điểm 'toán'trng 5 năm sắp xếp theo dạng 1 cột với 5 hàng

fig,axes = plt.subplots(3,1,figsize = (8,5),sharex = True)
#vẽ histogram cho từng năm và hiển thị các thông tin thống kê
for i, year in enumerate(recent_years_sorted):
    sns.histplot(recent_years[recent_years['year'] == year][sub],bins = 30,kde=False,ax = axes[i],edgecolor = 'black',color = 'orange')
    axes[i].set_title(f'{year}')
    axes[i].set_xlabel(f'Điểm {sub}')
    axes[i].set_ylabel('Số lượng')
    
    #tính toán các thông tin thống kê
    year_data = recent_years[recent_years['year'] == year][sub].dropna()
    mean = year_data.mean()
    median = year_data.median()
    std_dev = year_data.std()
    #p25 = year
    p70 = year_data.quantile(0.70)
    p80 = year_data.quantile(0.80)
    p90 = year_data.quantile(0.90)
    p93 = year_data.quantile(0.93)
    p95 = year_data.quantile(0.95)
    p97 = year_data.quantile(0.97)
    p99 = year_data.quantile(0.99)
    
    #Hieenr thi thông tin thống kê trên biể đồ
    textstr = (f'Mean: {mean:.2f}\nMedian: {median:.2f}\nSTD: {std_dev:.2f}\n'
               f'P70: {p70:.2f}\nP80:{p80:.2f}\n'
               f'P90: {p90:.2f}\nP93:{p93:.2f}\nP95: {p95:.2f}\nP97: {p97:.2f}\nP99: {p99:.2f}')
    props = dict(boxstyle = 'round',facecolor = 'wheat',alpha=0.5)
    axes[i].text(1.05,0.5,textstr,transform=axes[i].transAxes,fontsize=8.5,
                 verticalalignment='center',horizontalalignment='left',bbox = props)

plt.xticks(socre)    
plt.tight_layout()
plt.show()
#input 31 duwj doan chenh lech khối B
#lựa chọn tôt hợp môn cần phân tích,ví dụ : A
combo = 'B'
df_2023['bins'] = pd.cut(df_2023[combo],bins)
df_2024['bins'] = pd.cut(df_2024[combo],bins)


count_2023 = df_2023['bins'].value_counts().sort_index()
count_2024 = df_2024['bins'].value_counts().sort_index()
#tính toán sự chenh lệch trung bình số học sinh và khoảng tin cậy
mean_diff = count_2024.mean() - count_2023.mean()
std_diff = np.sqrt(count_2024.var() + count_2023.var())
confidence_interval = stats.norm.interval(0.95,loc = mean_diff,scale = std_diff / np.sqrt(len(count_2023)))
#hieenr thij keets qua
print("sự chênh lệch trung bình số học sinh: ",mean_diff)
print("Khoảng tin cậy 95% cho sự chênh lệch trung bình: ",confidence_interval)
#vẽ biểu đò so sánh số lượng học sinh trong mỗi khung điểm cho 2 năm
plt.figure(figsize=(10,4))
plt.bar(count_2023.index.astype(str),count_2023.values,width = 0.6,label = '2023',align='center',alpha = 0.5,color = 'lightskyblue')
plt.bar(count_2024.index.astype(str),count_2024.values,width = 0.6,label = '2024',align='edge',alpha = 0.5,color = 'tomato')
plt.xlabel('khung điểm')
plt.ylabel('số lượng học sinh')
plt.title(f'so sánh số lượng học sinh trong các khung điểm tổ hợp {combo} giữa năm 2023 và 2024')
plt.xticks(rotation = 'vertical')
plt.legend()
plt.show()

#input 32 group A1 😚😚😚😚😚
sub = 'A1'
#tạo histogram cho điểm 'toán'trng 5 năm sắp xếp theo dạng 1 cột với 5 hàng

fig,axes = plt.subplots(3,1,figsize = (8,5),sharex = True)
#vẽ histogram cho từng năm và hiển thị các thông tin thống kê
for i, year in enumerate(recent_years_sorted):
    sns.histplot(recent_years[recent_years['year'] == year][sub],bins = 30,kde=False,ax = axes[i],edgecolor = 'black',color = 'olive')
    axes[i].set_title(f'{year}')
    axes[i].set_xlabel(f'Điểm {sub}')
    axes[i].set_ylabel('Số lượng')
    
    #tính toán các thông tin thống kê
    year_data = recent_years[recent_years['year'] == year][sub].dropna()
    mean = year_data.mean()
    median = year_data.median()
    std_dev = year_data.std()
    #p25 = year
    p70 = year_data.quantile(0.70)
    p80 = year_data.quantile(0.80)
    p90 = year_data.quantile(0.90)
    p93 = year_data.quantile(0.93)
    p95 = year_data.quantile(0.95)
    p97 = year_data.quantile(0.97)
    p99 = year_data.quantile(0.99)
    
    #Hieenr thi thông tin thống kê trên biể đồ
    textstr = (f'Mean: {mean:.2f}\nMedian: {median:.2f}\nSTD: {std_dev:.2f}\n'
               f'P70: {p70:.2f}\nP80:{p80:.2f}\n'
               f'P90: {p90:.2f}\nP93:{p93:.2f}\nP95: {p95:.2f}\nP97: {p97:.2f}\nP99: {p99:.2f}')
    props = dict(boxstyle = 'round',facecolor = 'wheat',alpha=0.5)
    axes[i].text(1.05,0.5,textstr,transform=axes[i].transAxes,fontsize=8.5,
                 verticalalignment='center',horizontalalignment='left',bbox = props)

plt.xticks(socre)    
plt.tight_layout()
plt.show()
#input 33 duwj doan chenh lech khối A1
#lựa chọn tôt hợp môn cần phân tích,ví dụ : A
combo = 'A1'
df_2023['bins'] = pd.cut(df_2023[combo],bins)
df_2024['bins'] = pd.cut(df_2024[combo],bins)


count_2023 = df_2023['bins'].value_counts().sort_index()
count_2024 = df_2024['bins'].value_counts().sort_index()
#tính toán sự chenh lệch trung bình số học sinh và khoảng tin cậy
mean_diff = count_2024.mean() - count_2023.mean()
std_diff = np.sqrt(count_2024.var() + count_2023.var())
confidence_interval = stats.norm.interval(0.95,loc = mean_diff,scale = std_diff / np.sqrt(len(count_2023)))
#hieenr thij keets qua
print("sự chênh lệch trung bình số học sinh: ",mean_diff)
print("Khoảng tin cậy 95% cho sự chênh lệch trung bình: ",confidence_interval)
#vẽ biểu đò so sánh số lượng học sinh trong mỗi khung điểm cho 2 năm
plt.figure(figsize=(10,4))
plt.bar(count_2023.index.astype(str),count_2023.values,width = 0.6,label = '2023',align='center',alpha = 0.5,color = 'lightskyblue')
plt.bar(count_2024.index.astype(str),count_2024.values,width = 0.6,label = '2024',align='edge',alpha = 0.5,color = 'tomato')
plt.xlabel('khung điểm')
plt.ylabel('số lượng học sinh')
plt.title(f'so sánh số lượng học sinh trong các khung điểm tổ hợp {combo} giữa năm 2023 và 2024')
plt.xticks(rotation = 'vertical')
plt.legend()
plt.show()
#input 34 group C 😚😚😚😚😚
sub = 'C'
#tạo histogram cho điểm 'toán'trng 5 năm sắp xếp theo dạng 1 cột với 5 hàng

fig,axes = plt.subplots(3,1,figsize = (8,5),sharex = True)
#vẽ histogram cho từng năm và hiển thị các thông tin thống kê
for i, year in enumerate(recent_years_sorted):
    sns.histplot(recent_years[recent_years['year'] == year][sub],bins = 30,kde=False,ax = axes[i],edgecolor = 'black',color = 'lavender')
    axes[i].set_title(f'{year}')
    axes[i].set_xlabel(f'Điểm {sub}')
    axes[i].set_ylabel('Số lượng')
    
    #tính toán các thông tin thống kê
    year_data = recent_years[recent_years['year'] == year][sub].dropna()
    mean = year_data.mean()
    median = year_data.median()
    std_dev = year_data.std()
    #p25 = year
    p70 = year_data.quantile(0.70)
    p80 = year_data.quantile(0.80)
    p90 = year_data.quantile(0.90)
    p93 = year_data.quantile(0.93)
    p95 = year_data.quantile(0.95)
    p97 = year_data.quantile(0.97)
    p99 = year_data.quantile(0.99)
    
    #Hieenr thi thông tin thống kê trên biể đồ
    textstr = (f'Mean: {mean:.2f}\nMedian: {median:.2f}\nSTD: {std_dev:.2f}\n'
               f'P70: {p70:.2f}\nP80:{p80:.2f}\n'
               f'P90: {p90:.2f}\nP93:{p93:.2f}\nP95: {p95:.2f}\nP97: {p97:.2f}\nP99: {p99:.2f}')
    props = dict(boxstyle = 'round',facecolor = 'wheat',alpha=0.5)
    axes[i].text(1.05,0.5,textstr,transform=axes[i].transAxes,fontsize=8.5,
                 verticalalignment='center',horizontalalignment='left',bbox = props)

plt.xticks(socre)    
plt.tight_layout()
plt.show()

#input 35 duwj doan chenh lech khối C
#lựa chọn tôt hợp môn cần phân tích,ví dụ : A
combo = 'C'
df_2023['bins'] = pd.cut(df_2023[combo],bins)
df_2024['bins'] = pd.cut(df_2024[combo],bins)


count_2023 = df_2023['bins'].value_counts().sort_index()
count_2024 = df_2024['bins'].value_counts().sort_index()
#tính toán sự chenh lệch trung bình số học sinh và khoảng tin cậy
mean_diff = count_2024.mean() - count_2023.mean()
std_diff = np.sqrt(count_2024.var() + count_2023.var())
confidence_interval = stats.norm.interval(0.95,loc = mean_diff,scale = std_diff / np.sqrt(len(count_2023)))
#hieenr thij keets qua
print("sự chênh lệch trung bình số học sinh: ",mean_diff)
print("Khoảng tin cậy 95% cho sự chênh lệch trung bình: ",confidence_interval)
#vẽ biểu đò so sánh số lượng học sinh trong mỗi khung điểm cho 2 năm
plt.figure(figsize=(10,4))
plt.bar(count_2023.index.astype(str),count_2023.values,width = 0.6,label = '2023',align='center',alpha = 0.5,color = 'lightskyblue')
plt.bar(count_2024.index.astype(str),count_2024.values,width = 0.6,label = '2024',align='edge',alpha = 0.5,color = 'tomato')
plt.xlabel('khung điểm')
plt.ylabel('số lượng học sinh')
plt.title(f'so sánh số lượng học sinh trong các khung điểm tổ hợp {combo} giữa năm 2023 và 2024')
plt.xticks(rotation = 'vertical')
plt.legend()
plt.show()
#input 36 group D 😚😚😚😚😚
sub = 'D'
#tạo histogram cho điểm 'toán'trng 5 năm sắp xếp theo dạng 1 cột với 5 hàng

fig,axes = plt.subplots(3,1,figsize = (8,5),sharex = True)
#vẽ histogram cho từng năm và hiển thị các thông tin thống kê
for i, year in enumerate(recent_years_sorted):
    sns.histplot(recent_years[recent_years['year'] == year][sub],bins = 30,kde=False,ax = axes[i],edgecolor = 'black',color = 'silver')
    axes[i].set_title(f'{year}')
    axes[i].set_xlabel(f'Điểm {sub}')
    axes[i].set_ylabel('Số lượng')
    
    #tính toán các thông tin thống kê
    year_data = recent_years[recent_years['year'] == year][sub].dropna()
    mean = year_data.mean()
    median = year_data.median()
    std_dev = year_data.std()
    #p25 = year
    p70 = year_data.quantile(0.70)
    p80 = year_data.quantile(0.80)
    p90 = year_data.quantile(0.90)
    p93 = year_data.quantile(0.93)
    p95 = year_data.quantile(0.95)
    p97 = year_data.quantile(0.97)
    p99 = year_data.quantile(0.99)
    
    #Hieenr thi thông tin thống kê trên biể đồ
    textstr = (f'Mean: {mean:.2f}\nMedian: {median:.2f}\nSTD: {std_dev:.2f}\n'
               f'P70: {p70:.2f}\nP80:{p80:.2f}\n'
               f'P90: {p90:.2f}\nP93:{p93:.2f}\nP95: {p95:.2f}\nP97: {p97:.2f}\nP99: {p99:.2f}')
    props = dict(boxstyle = 'round',facecolor = 'wheat',alpha=0.5)
    axes[i].text(1.05,0.5,textstr,transform=axes[i].transAxes,fontsize=8.5,
                 verticalalignment='center',horizontalalignment='left',bbox = props)

plt.xticks(socre)    
plt.tight_layout()
plt.show()

#input 37 duwj doan chenh lech khối D
#lựa chọn tôt hợp môn cần phân tích,ví dụ : A
combo = 'D'
df_2023['bins'] = pd.cut(df_2023[combo],bins)
df_2024['bins'] = pd.cut(df_2024[combo],bins)


count_2023 = df_2023['bins'].value_counts().sort_index()
count_2024 = df_2024['bins'].value_counts().sort_index()
#tính toán sự chenh lệch trung bình số học sinh và khoảng tin cậy
mean_diff = count_2024.mean() - count_2023.mean()
std_diff = np.sqrt(count_2024.var() + count_2023.var())
confidence_interval = stats.norm.interval(0.95,loc = mean_diff,scale = std_diff / np.sqrt(len(count_2023)))
#hieenr thij keets qua
print("sự chênh lệch trung bình số học sinh: ",mean_diff)
print("Khoảng tin cậy 95% cho sự chênh lệch trung bình: ",confidence_interval)
#vẽ biểu đò so sánh số lượng học sinh trong mỗi khung điểm cho 2 năm
plt.figure(figsize=(10,4))
plt.bar(count_2023.index.astype(str),count_2023.values,width = 0.6,label = '2023',align='center',alpha = 0.5,color = 'lightskyblue')
plt.bar(count_2024.index.astype(str),count_2024.values,width = 0.6,label = '2024',align='edge',alpha = 0.5,color = 'tomato')
plt.xlabel('khung điểm')
plt.ylabel('số lượng học sinh')
plt.title(f'so sánh số lượng học sinh trong các khung điểm tổ hợp {combo} giữa năm 2023 và 2024')
plt.xticks(rotation = 'vertical')
plt.legend()
plt.show()

################🍔🍔🍔
#pểcntile input 38
#cacs toor howpj moon caanf phaan tichs 
combinations = ['A', 'A1', 'B', 'C', 'D']
#cac percentile can tinh toan
percentiles = list(range(70,101,2))
#tao dataframe de luu ket qua

percentile_df = pd.DataFrame(index=percentiles)

#tinh toan cac chi so perccentile
for combo in combinations:
    data = df_data_map[df_data_map['year'] == year][combo].dropna()
    percentile_values = np.percentile(data,percentiles)
    percentile_df[f'{combo}_{year}'] = percentile_values
#hien thi ket qua
percentile_df = percentile_df.T
percentile_df.index.name = 'Combination_Year'

print(percentile_df)



#input 39 sorrelation🤣🤣🤣🤣🤣🤣
df_2024 = sampled_data[sampled_data['year'] == 2024]
#chon cac cot diem so cua cac mon hoc
subjects_scores = df_2024[['toan','ngu_van','ngoai_ngu','vat_li','hoa_hoc','sinh_hoc','lich_su','dia_li','gdcd']]

#tinh toan ma tran tuong quang
correlation_matrix = subjects_scores.corr()
#ve bieu do heatmap cua ma tran tuong quang
plt.figure(figsize=(10,6))
sns.heatmap(correlation_matrix,annot = True,cmap = 'YlGn',fmt = '.2f')
plt.title('Heatmap của ma trận tương quan điểm số các môn thi năm 2024')
plt.show()
#input 40 tương quang cac khoi🙄🙄🙄🙄🙄🙄
sampled_data['A'] = sampled_data['toan'] + sampled_data['vat_li'] + sampled_data['hoa_hoc']
sampled_data['A1'] = sampled_data['toan'] + sampled_data['vat_li'] + sampled_data['ngoai_ngu']
sampled_data['B'] = sampled_data['toan'] + sampled_data['hoa_hoc'] + sampled_data['sinh_hoc']
sampled_data['C'] = sampled_data['ngu_van'] + sampled_data['lich_su'] + sampled_data['dia_li']
sampled_data['D'] = sampled_data['toan'] + sampled_data['ngoai_ngu'] + sampled_data['ngu_van']
#loc du lieu cho 2024
df_2024 = sampled_data[sampled_data['year']==2024]
#chon cac cot diem so cua cac mon hoc
group_scores = df_2024[['A','A1','B','C','D']]
#tinh toan ma tran tuong quang
correlation_matrix = group_scores.corr()
#ve bieu do heatmap cua ma tran tuong quang
plt.figure(figsize=(6,3))
sns.heatmap(correlation_matrix,annot = True,cmap = 'YlGn',fmt = '.2f')
plt.title('Heatmap của ma trận tương quan điểm số các Khối năm 2024')
plt.show()
#input 41 cuoi tuong quang cua 4 năm🥱🥱🥱🥱🥱🥱🥱🥱😴
#danh sach các năm cần phân tích
years = [2021,2022,2023,2024]
#tao một figure chua cac heatmap
fig,axes = plt.subplots(2,2,figsize = (10,5))
axes = axes.flatten()

#ve heatmap cho tung nam
for i,year in enumerate(years):
    df_year = sampled_data[sampled_data['year'] == year]
    group_scores = df_year[['A','A1','B','C','D']]
    correlation_matrix = group_scores.corr()
    sns.heatmap(correlation_matrix, annot = True,cmap = 'PuBu',fmt = '.2f',ax = axes[i])
    axes[i].set_title(f'Correlation matrix by {year}')
    
#điều chỉnh khoảng cách giữa các subplots
plt.subplots_adjust(wspace = 0.5,hspace = 0.6)
plt.tight_layout()
plt.show() 
##############################################################################################

#Mô hình Random Forest Dự Đoán Khối A
# Mô hình Random Forest dự đoán khối A (Toán + Lý + Hóa) từ các môn không thuộc khối A
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt

df_data_all = pd.concat([df_24, df_23, df_22, df_20_21], ignore_index=True)

# Tạo biến mục tiêu cho khối A
df_data_all['A'] = df_data_all['toan'] + df_data_all['vat_li'] + df_data_all['hoa_hoc']

# Chọn đặc trưng (các môn không thuộc khối A) và mục tiêu
features = ['ngu_van', 'ngoai_ngu', 'sinh_hoc', 'lich_su', 'dia_li', 'gdcd']
target = 'A'

# Lọc dữ liệu từ năm 2020-2024 và xử lý giá trị thiếu
df_model = df_data_all[df_data_all['year'].astype(str).str.contains('2020|2021|2022|2023|2024')].copy()
df_model[features + [target]] = df_model[features + [target]].fillna(0)

# Chuẩn bị dữ liệu cho mô hình
X = df_model[features]
y = df_model[target]

# Chia dữ liệu thành tập huấn luyện và kiểm tra
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Huấn luyện mô hình Random Forest
model_rf = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
model_rf.fit(X_train, y_train)

# Dự đoán
y_pred = model_rf.predict(X_test)

# Đánh giá mô hình
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print(f"Sai số bình phương trung bình (MSE): {mse:.2f}")
print(f"Hệ số xác định (R²): {r2:.2f}")

# Vẽ biểu đồ tầm quan trọng của đặc trưng
importances = model_rf.feature_importances_
plt.figure(figsize=(8, 4))
sns.barplot(x=importances, y=features, palette='viridis')
plt.xlabel('Tầm quan trọng của đặc trưng')
plt.title('Tầm quan trọng của các môn đối với dự đoán điểm khối A (2020–2024)')
plt.tight_layout()
plt.show()

# Vẽ biểu đồ giá trị thực tế so với dự đoán
plt.figure(figsize=(8, 4))
plt.scatter(y_test, y_pred, alpha=0.5, color='blue')
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
plt.xlabel('Điểm khối A thực tế')
plt.ylabel('Điểm khối A dự đoán')
plt.title('So sánh điểm khối A thực tế và dự đoán')
plt.tight_layout()
plt.show()


#Logistic Regression được sử dụng để dự đoán xem điểm trung bình tổng của một thí sinh
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
df_20_21 = df_20_21.sort_values(by='sbd', ascending=True)
print("2 dòng đầu tiên của df_20_21 sau khi sắp xếp:", df_20_21.head(2))

# Gộp dữ liệu
df_data_all = pd.concat([df_24, df_23, df_22, df_20_21], ignore_index=True)

# Kiểm tra số dòng tổng cộng
print("Tổng số dòng sau khi gộp:", len(df_data_all))

# Tạo biến mục tiêu: 1 nếu điểm trung bình tổng >= 5.0, 0 nếu < 5.0
subjects = ['toan', 'ngu_van', 'ngoai_ngu', 'vat_li', 'hoa_hoc', 'sinh_hoc', 'lich_su', 'dia_li', 'gdcd']
df_data_all['total_score'] = df_data_all[subjects].sum(axis=1, skipna=True)
df_data_all['avg_score'] = df_data_all['total_score'] / len(subjects)
df_data_all['target'] = (df_data_all['avg_score'] >= 5.0).astype(int)
features = subjects

# Lọc dữ liệu từ năm 2020-2024 và xử lý giá trị thiếu
df_model = df_data_all[df_data_all['year'].astype(str).str.contains('2020|2021|2022|2023|2024')].copy()
df_model[features] = df_model[features].fillna(0)

# Chuẩn bị dữ liệu cho mô hình
X = df_model[features]
y = df_model['target']

# Chia dữ liệu thành tập huấn luyện (90%) và kiểm tra (10%)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.1, random_state=42)

# Huấn luyện mô hình Logistic Regression
model_lr = LogisticRegression(max_iter=1000, random_state=42, n_jobs=-1)
model_lr.fit(X_train, y_train)

# Dự đoán trên tập kiểm tra
y_pred = model_lr.predict(X_test)

# Đánh giá mô hình
accuracy = accuracy_score(y_test, y_pred)
print(f"Độ chính xác (Accuracy): {accuracy:.2f}")
'''
# Ma trận nhầm lẫn
cm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(6, 4))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
plt.title('Ma trận nhầm lẫn')
plt.xlabel('Dự đoán')
plt.ylabel('Thực tế')
plt.xticks([0.5, 1.5], ['< 5.0', '>= 5.0'])
plt.yticks([0.5, 1.5], ['< 5.0', '>= 5.0'])
plt.tight_layout()
plt.show()
'''
# Báo cáo phân loại
print("Báo cáo phân loại:")
print(classification_report(y_test, y_pred, target_names=['< 5.0', '>= 5.0']))











