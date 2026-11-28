##Main file to manage test file execution and general processes file execution
import csvRecording as c
import simulation as b

c.delete_csv()
# c.create_csv_file(b.bodies, 'n-body.csv')
c.record_positions(b.bodies, 'n-body.csv')