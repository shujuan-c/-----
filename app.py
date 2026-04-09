from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_jwt_extended import (
    JWTManager, create_access_token,
    jwt_required, get_jwt_identity
)

app = Flask(__name__)
CORS(app)

app.config['JWT_SECRET_KEY'] = 'abc123xyz456'
jwt = JWTManager(app)

# 模拟数据
data_list = [
    {"id": 1, "title": "用户数据1", "content": "需要登录才能看"},
    {"id": 2, "title": "用户数据2", "content": "有权限控制"},
    {"id": 3, "title": "用户数据3", "content": "安全接口"}
]

# 登录
@app.route('/api/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')
    if username == 'admin' and password == '123456':
        token = create_access_token(identity=username)
        return jsonify(code=200, msg="登录成功", token=token)
    return jsonify(code=401, msg="账号或密码错误")

# 列表
@app.route('/api/list')
@jwt_required()
def get_list():
    return jsonify(data_list)

# 新增
@app.route('/api/add', methods=['POST'])
@jwt_required()
def add():
    new_item = request.json
    new_id = max(item['id'] for item in data_list) + 1
    data_list.append({
        "id": new_id,
        "title": new_item['title'],
        "content": new_item['content']
    })
    return jsonify(code=200, msg="添加成功")

# 编辑
@app.route('/api/edit', methods=['POST'])
@jwt_required()
def edit():
    item = request.json
    for i in data_list:
        if i['id'] == item['id']:
            i['title'] = item['title']
            i['content'] = item['content']
            return jsonify(code=200, msg="编辑成功")
    return jsonify(code=404, msg="不存在")

# 删除
@app.route('/api/del/<int:id>', methods=['GET'])
@jwt_required()
def delete(id):
    global data_list
    data_list = [i for i in data_list if i['id'] != id]
    return jsonify(code=200, msg="删除成功")

if __name__ == '__main__':
    app.run(debug=True)