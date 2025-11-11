from django import forms

def check_for_a(value):
    if value[0].lower()=='a':
        raise forms.ValidationError("start with a")

def check_for_length(value):
    if len(value)<5:
        raise forms.ValidationError("length should be more than 5")
    
class StudentForm(forms.Form):
    stname=forms.CharField(validators=[check_for_a,check_for_length])
    stage=forms.IntegerField()
    stemail=forms.EmailField(validators=[check_for_a,check_for_length])
    reemail=forms.EmailField()
    botcatcher=forms.CharField(widget=forms.HiddenInput,required=False)

    def clean(self):
        print(str(self.cleaned_data))
        se=self.cleaned_data['stemail']
        re=self.cleaned_data['reemail']
        if se!=re:
            raise forms.ValidationError("email not matched")
        
        
    def clean_stage(self):
        stg=self.cleaned_data['stage']
        if stg<18:
            raise forms.ValidationError("age must be above 18")


    def clean_botcatcher(self):
        bot=self.cleaned_data['botcatcher']
        if len(bot)>0:
            raise forms.ValidationError("bot detected")