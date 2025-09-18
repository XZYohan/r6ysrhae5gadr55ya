# proto.py
class ProtobufUtils:
    def decode_protobuf(self, hex_data: str, proto_cls):
        """
        Decode hex-encoded protobuf bytes into a proto object.
        """
        obj = proto_cls()
        obj.ParseFromString(bytes.fromhex(hex_data))
        return obj

    def encode_protobuf(self, proto_obj):
        """
        Encode proto object to raw bytes.
        """
        return proto_obj.SerializeToString()
