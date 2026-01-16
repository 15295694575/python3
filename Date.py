from datetime import datetime,timedelta

class Date:
    def __init__(self,year,month,day):
        self.year = year
        self.month = month
        self.day = day
        self.__validate_date()
        self.__date = datetime(year,month,day)

    def format(self, fmt='yyyy-MM-dd'):
        # 创建字典
        replacements = {
            'yyyy':f'{self.year:04d}',
            'yy':f'{self.year:02d}',
            'MM':f'{self.month:02d}',
            'M':f'{self.month}',
            'dd':f'{self.day:02d}',
            'd':f'{self.day}'
        }

        # 替换
        result = fmt
        for key,value in replacements.items():
            result = result.replace(key,value)
        
        return result

    def __validate_date(self):
        # 验证日期是否合法
        try:
            datetime(self.year,self.month,self.day)
        except ValueError as e:
            raise ValueError(f"无效的日期: {self.year}-{self.month}-{self.day}") from e
    
    def __get_weekday_name(self, style='full_cn'):
        """获取星期名称"""
        weekday = self.__date.weekday()
        
        weekdays = {
            'full_en': ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
            'full_cn': ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"],
            'abbr_en': ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
            'abbr_cn': ["一", "二", "三", "四", "五", "六", "日"],
        }
        
        return weekdays.get(style, weekdays['full_cn'])[weekday]

    
    def __str__(self):
        # 默认格式：yyyy-MM-dd
        return self.format('yyyy-MM-dd')
    
    def __repr__(self):
        return f"Date({self.year}, {self.month}, {self.day})"
    
    # 运算符重载
    def __add__(self,days):
        # 重载+运算符：日期+天数
        new_date = self.__date + timedelta(days=days)
        return Date(new_date.year,new_date.month,new_date.day)
    
    def __radd__(self,days):
        # 重载+运算符：天数+日期
        return self.__add__(days)
    
    def __sub__(self,other):
        # 重载-运算符：日期-天数  或 日期-日期
        if(isinstance(other,int)):
            new_date = self.__date- timedelta(days=other)
            return Date(new_date.year,new_date.month,new_date.day)
        elif (isinstance(other,Date)):
            return(self-other.date).days
        else:
            raise TypeError('不支持的类型')
        
    # 属性
    @property
    def weekday(self):
        return self.__get_weekday_name()
    
# 模块级别变量
VERSION = 'V1.0.0'
AUTHOR = 'Yinyj'

# 测试 直接执行
if __name__ == "__main__":
    d1 = Date(2026,1,16)
    d2 = Date(2028,1,16)

    print(d1.weekday)
