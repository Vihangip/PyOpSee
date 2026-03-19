const TESTS_META = [
  {name:"test_encode_token",          group:"auth"},
  {name:"test_decode_token_valid",    group:"auth"},
  {name:"test_decode_token_expired",  group:"auth"},
  {name:"test_refresh_token",         group:"auth"},
  {name:"test_get_auth_url_known",    group:"auth"},
  {name:"test_get_auth_url_unknown",  group:"auth"},
  {name:"test_exchange_code_ok",      group:"auth"},
  {name:"test_generate_api_key",      group:"auth"},
  {name:"test_list_users",            group:"endpoints"},
  {name:"test_get_user_found",        group:"endpoints"},
  {name:"test_get_user_not_found",    group:"endpoints"},
  {name:"test_create_user_ok",        group:"endpoints"},
  {name:"test_create_user_bad_json",  group:"endpoints"},
  {name:"test_checkout_empty_cart",   group:"endpoints"},
  {name:"test_validate_email_valid",  group:"utils"},
  {name:"test_validate_email_invalid",group:"utils"},
  {name:"test_validate_password_ok",  group:"utils"},
  {name:"test_validate_password_short",group:"utils"},
  {name:"test_cache_get_hit",         group:"utils"},
  {name:"test_cache_get_miss",        group:"utils"},
  {name:"test_cache_invalidate",      group:"utils"},
  {name:"test_humanize_seconds",      group:"utils"},
  {name:"test_humanize_minutes",      group:"utils"},
];

const CLASSES_META = {
  "Top-Level-Functions": {
    "size": 10,
    "branches": 5,
  },
  "Token" : {
    "size": 15,
    "branches": 3,
  },
  "URL" : {
    "size": 20,
    "branches": 7,  
  }
}

const FUNCTIONS_META = {
  "Top-Level-Functions.foo": {
    "size": 8,
    "branches": 5,
  },
  "Top-Level-Functions.bar": {
    "size": 18,
    "branches": 5,
  },
  "Top-Level-Functions.foo3": {
    "size": 12,
    "branches": 1,
  },
  "Top-Level-Functions.bar3": {
    "size": 18,
    "branches": 5,
  },
  "Token.foo2" : {
    "size": 5,
    "branches": 1,
  },
  "Token.bar2" : {
    "size": 20,
    "branches": 8,
  },
  "URL.foo4" : {
    "size": 17,
    "branches": 2,  
  },
  "URL.bar4" : {
    "size": 6,
    "branches": 7,  
  }
}

const TEST_COVERAGE_NEW = {
  "test_encode_token": {
    "Top-Level-Functions": {
      "foo": {
        branch_hit_ids: ["aa1", "aa2", "aa3"],
      },
      "bar": {
        branch_hit_ids: ["bb1", "bb3"],
      },
      all_branches_hit_ids: ["aa1", "aa2", "aa3", "bb1", "bb3"] 
    },
    "Token": {
      "foo2": {
        branch_hit_ids: ["a1", "a2", "a3"],
      },
      "bar2": {
        branch_hit_ids: ["b1", "b3"],
      },
      all_branches_hit_ids: ["a1", "a2", "a3", "b1", "b3"] 
    }
  },
  "test_get_auth_url_known": {
    "Top-Level-Functions": {
      "foo3": {
        branch_hit_ids: ["ab1", "ab2", "ab3"],
      },
      "bar3": {
        branch_hit_ids: ["ba1", "ba3"],
      },
      all_branches_hit_ids: ["ab1", "ab2", "ab3", "ba1", "ba3"] 
    },
    "URL": {
      "foo4": {
        branch_hit_ids: ["xy1", "xy2", "xy3"],
      },
      "bar4": {
        branch_hit_ids: ["yy1", "yy3"],
      },
      all_branches_hit_ids: ["xy1", "xy2", "xy3", "yy1", "yy3"] 
    }
  }
}

// ids would be unique, but a single line can be associated to one or two ids
const ID_TO_LINE_MAP = {"a1": 1, "b1": 2, "b3": 2, "a2": 4, "a3": 6, "aa1": 6, "aa2": 11, "aa3": 13, "bb1": 14, "bb3": 18, "ab1": 18, "ab2": 21, "ab3": 23, "ba1": 25, "ba3": 25, "xy1": 31, "xy2": 37, "xy3": 39, "yy1": 40, "yy3": 45};

// assume this has all the lines that are in the ID_TO_LINE_MAP lines, but not necessarily all lines in the file
const PY_CODE = {
  1: "def add(a, b):",
  2: "    return a + b",
  4: "def encode_token(user_id):",
  5: "    payload = {",
  6: "        'sub': user_id,",
  7: "        'exp': datetime.utcnow()",
  9: "    return jwt.encode(payload, SECRET_KEY)",
  11: "def decode_token(token):",
  16: "        raise AuthError('Token expired')",
  17: "    except jwt.InvalidTokenError:",
  18: "        raise AuthError('Invalid token')",
  23: "        return None",
  24: "    return encode_token(user_id)"
}