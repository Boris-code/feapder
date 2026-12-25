# -*- coding: utf-8 -*-
"""连接失败时日志里要能看到真正的异常信息（issue #315）"""
from unittest import mock

from feapder.db import mysqldb


def test_connect_failure_log_contains_exception():
    with mock.patch.object(
        mysqldb, "PooledDB", side_effect=Exception("Access denied")
    ), mock.patch.object(mysqldb, "log") as log:
        mysqldb.MysqlDB(
            ip="127.0.0.1",
            port=3306,
            db="test_db",
            user_name="user",
            user_pass="pass",
            charset="utf8mb4",
        )

    message = log.error.call_args[0][0]
    assert "exception: Access denied" in message
    assert "charset: utf8mb4" in message
