const TESTS_META = [
  { id: "t01", name: "test_encode_token" },
  { id: "t02", name: "test_decode_token_valid" },
  { id: "t03", name: "test_decode_token_expired" },
  { id: "t04", name: "test_refresh_token" },
  { id: "t05", name: "test_get_auth_url_known" },
];

const TEST_COVERAGE = {
  t01: {
    "c01": {
      "m03": {
        branch_hit_lines: {
          5: { is_implicit_else: false,  }, // key is line number
        },
        lines: 7
      },
      all_branch_hit_lines: [5] // aggregate to the class level
    },
    "c00": {
      "m04": { // example top level function under dummy "top level func" class (c00 in this case)
        branch_hit_lines: {
          12: { is_implicit_else: false  }
        },
        lines: 9
      },
      "m05": { // example top level function
        branch_hit_lines: {
          21: { is_implicit_else: true  },
          22: { is_implicit_else: false },
          24: { is_implicit_else: false }
        },
        lines: 29
      },
      all_branch_hit_lines: [12, 21, 22, 24] // aggregate to the class level
    },
    "c02": {
      "m03": {
        line_no: {
          88: { is_implicit_else: false}
        },
        lines: 3
      },
      all_branch_hit_lines: [88]
    }
  },
  t02: {
    "c03": {
      "m01": {
        branch_hit_lines: {
          5: { is_implicit_else: true },
          10: { is_implicit_else: false },
          20: { is_implicit_else: true }
        }
      },
      "m02": {
        branch_hit_lines: {
          15: { is_implicit_else: true },
          110: { is_implicit_else: false },
          210: { is_implicit_else: true }
        }
      },
      all_branch_hit_lines: [5, 10, 20, 15, 110, 210]
    },
    "c01": {
      "m03": {
        branch_hit_lines: {
          5: { is_implicit_else: false }, // key is line number
        }
      },
      all_branch_hit_lines: [5] // aggregate to the class level (if applicable)
    },
    "c02": {
      "m03": {
        line_no: {
          88: { is_implicit_else: false }
        }
      },
      all_branch_hit_lines: [88]
    }
  }
}


const PY_CODE = {
  "1": "def add(a, b):",
  "2": "    return a + b",
  "4": "def encode_token(user_id):",
  "5": "    payload = {",
  "6": "        'sub': user_id,",
  "7": "        'exp': datetime.utcnow()",
  "9": "    return jwt.encode(payload, SECRET_KEY)",
  "11": "def decode_token(token):",
  "16": "        raise AuthError('Token expired')",
  "17": "    except jwt.InvalidTokenError:",
  "18": "        raise AuthError('Invalid token')",
  "23": "        return None",
  "24": "    return encode_token(user_id)"
}

const BRANCH_TOTALS = [
  { id: "c01", total: 10 },
  { id: "c02", total: 4 },
  { id: "m03", total: 17 },
  { id: "m04", total: 10 },
  { id: "m05", total: 19 },
];