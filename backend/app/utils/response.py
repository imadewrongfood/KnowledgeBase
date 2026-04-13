from flask import jsonify

def success(data=None, msg="操作成功"):
    """成功响应"""
    return jsonify({
        "code": 200,
        "msg": msg,
        "data": data if data is not None else {}
    }), 200

def fail(msg="操作失败", code=400, data=None):
    """失败响应"""
    return jsonify({
        "code": code,
        "msg": msg,
        "data": data if data is not None else {}
    }), code

def unauthorized(msg="未登录或Token过期"):
    """未授权响应"""
    return jsonify({
        "code": 401,
        "msg": msg,
        "data": {}
    }), 401