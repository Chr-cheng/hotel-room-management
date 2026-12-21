package com.hotel.common;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;

class ApiResultTest {

    @Test
    void okWrapsData() {
        ApiResult<String> result = ApiResult.ok("ok");
        assertEquals(0, result.code());
        assertEquals("ok", result.data());
    }

    @Test
    void failHasNoData() {
        ApiResult<Void> result = ApiResult.fail(400, "参数错误");
        assertEquals(400, result.code());
        assertNull(result.data());
    }
}
