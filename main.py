import flask

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

app = flask.Flask(__name__)

@app.route('/verify_3ca0e9c22fe445c6.txt')
def verify():
    text = "74547845|e88393abde6c778a46c2ebb202353ba5"
    return flask.Response(text, mimetype='text/plain')



if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)