import chessboard
import unittest
import colors

class TestChessboard(unittest.TestCase):

    def __init__(self, methodName: str = "runTest") -> None:
        self.board = chessboard.ChessBoard(100)
        super().__init__(methodName)

    def test_get_file(self):
        assert "a" == self.board.get_file(0)
        assert "b" == self.board.get_file(1)
        assert "c" == self.board.get_file(2)
        assert "d" == self.board.get_file(3)
        assert "e" == self.board.get_file(4)
        assert "f" == self.board.get_file(5)
        assert "g" == self.board.get_file(6)
        assert "h" == self.board.get_file(7)

    def test_get_row(self):
        for i in range(8):
            assert 8 - i == int(self.board.get_row(i))

    def test_get_clicked_square(self):
        assert "a8" == self.board.get_clicked_square((0,0))
        assert "b8" == self.board.get_clicked_square((100,0))
        assert "c8" == self.board.get_clicked_square((200,0))
        assert "d8" == self.board.get_clicked_square((300,0))
        assert "e8" == self.board.get_clicked_square((400,0))
        assert "f8" == self.board.get_clicked_square((500,0))
        assert "g8" == self.board.get_clicked_square((600,0))
        assert "h8" == self.board.get_clicked_square((700,0))
    
    def test_str(self):
        assert f"{self.board.configuration}" == "{'a8': 'r', 'b8': 'n', 'c8': 'b', 'd8': 'q', 'e8': 'k', 'f8': 'b', 'g8': 'n', 'h8': 'r', 'a7': 'p', 'b7': 'p', 'c7': 'p', 'd7': 'p', 'e7': 'p', 'f7': 'p', 'g7': 'p', 'h7': 'p', 'a2': 'P', 'b2': 'P', 'c2': 'P', 'd2': 'P', 'e2': 'P', 'f2': 'P', 'g2': 'P', 'h2': 'P', 'a1': 'R', 'b1': 'N', 'c1': 'B', 'd1': 'Q', 'e1': 'K', 'f1': 'B', 'g1': 'N', 'h1': 'R'}"
    
    def test_get_square_coordinates(self):
        square = "a8"
        coordinates = self.board.get_square_coordinates(square)
        assert (0, -20) == coordinates
        square = "h1"
        coordinates = self.board.get_square_coordinates(square)
        assert (700, 680) == coordinates

    def test_did_click_on_player_piece(self):
        square = "a1"
        assert True == self.board.did_click_on_player_piece(square)
        self.board.switch_player()
        assert False == self.board.did_click_on_player_piece(square)
        square = "h8"
        self.board.switch_player()
        assert False == self.board.did_click_on_player_piece(square)
        self.board.switch_player()
        assert True == self.board.did_click_on_player_piece(square)
        square = "e4"
        self.board.switch_player()
        assert False == self.board.did_click_on_player_piece(square)
        self.board.switch_player()
        assert False == self.board.did_click_on_player_piece(square)
        
    def test_get_piece(self):
        assert self.board.ROOK == self.board.get_piece("a1")
        assert self.board.KNIGHT == self.board.get_piece("b1")
        assert self.board.BISHOP == self.board.get_piece("c1")
        assert self.board.QUEEN == self.board.get_piece("d1")
        assert self.board.KING == self.board.get_piece("e1")
        assert self.board.BISHOP == self.board.get_piece("f1")
        assert self.board.KNIGHT == self.board.get_piece("g1")
        assert self.board.ROOK == self.board.get_piece("h1")
        assert self.board.PAWN == self.board.get_piece("a2")
        assert self.board.PAWN == self.board.get_piece("b2")
        assert self.board.PAWN == self.board.get_piece("c2")
        assert self.board.PAWN == self.board.get_piece("d2")
        assert self.board.PAWN == self.board.get_piece("e2")
        assert self.board.PAWN == self.board.get_piece("f2")
        assert self.board.PAWN == self.board.get_piece("g2")
        assert self.board.PAWN == self.board.get_piece("h2")
        try:
            self.board.get_piece("a3")
        except Exception as e:
            assert "No piece found on a3" == f"{e}"

    def test_get_white_pawn_legal_moves(self):
        legal_moves = self.board.get_pawn_legal_moves("a2")
        assert len(legal_moves) == 2
        assert "a3" in legal_moves
        assert "a4" in legal_moves
        legal_moves = self.board.get_pawn_legal_moves("b2")
        assert len(legal_moves) == 2
        assert "b3" in legal_moves
        assert "b4" in legal_moves
        # Put a pawn in a non-starting position
        self.board.configuration["h3"] = "P"
        legal_moves = self.board.get_pawn_legal_moves("h3")
        assert len(legal_moves) == 1
        assert "h4" in legal_moves
        # Block 2 squares in front of a pawn
        self.board.configuration["a4"] = "p"
        legal_moves = self.board.get_pawn_legal_moves("a2")
        assert len(legal_moves) == 1
        assert "a3" in legal_moves
        # Add a piece to take for the pawn
        self.board.configuration["b3"] = "b"
        legal_moves = self.board.get_pawn_legal_moves("a2")
        assert len(legal_moves) == 2
        assert "b3" in legal_moves
        assert "a3" in legal_moves
        # Block the square in front of the pawn
        self.board.configuration["a3"] = "p"
        legal_moves = self.board.get_pawn_legal_moves("a2")
        assert len(legal_moves) == 1
        assert "b3" in legal_moves
        # Remove the piece to take for the pawn
        self.board.configuration["b3"] = None
        legal_moves = self.board.get_pawn_legal_moves("a2")
        assert len(legal_moves) == 0
        # Leave only the piece in front of the pawn
        self.board.configuration["a4"] = None
        legal_moves = self.board.get_pawn_legal_moves("a2")
        assert len(legal_moves) == 0
        # Reinitialize the board in a specific configuration
        self.board = chessboard.ChessBoard(100, fen="K7/1rq3P1/8/8/8/8/8/8 w KQkq - 0 1")
        legal_moves = self.board.get_pawn_legal_moves("g7")
        assert len(legal_moves) == 1
        self.board = chessboard.ChessBoard(100, "K7/1r6/2q5/8/8/8/P7/8" + self.board.get_default_fen_end())
        legal_moves = self.board.get_pawn_legal_moves("a2")
        assert len(legal_moves) == 2

    def test_is_pawn_stuck(self):
        assert False == self.board.is_pawn_stuck("a2")
        self.board.configuration["a3"] = "p"
        assert True == self.board.is_pawn_stuck("a2")

    def test_get_black_pawn_legal_moves(self):
        legal_moves = self.board.get_pawn_legal_moves("a7")
        assert len(legal_moves) == 2
        assert "a6" in legal_moves
        assert "a5" in legal_moves
        legal_moves = self.board.get_pawn_legal_moves("e7")
        assert len(legal_moves) == 2
        assert "e6" in legal_moves
        assert "e5" in legal_moves

    def test_get_pieces_attacked_by(self):
        self.board.move("b7", "b3")
        attacked_squares = self.board.get_pieces_attacked_by("a2")
        assert len(attacked_squares) == 1
        assert "b3" in attacked_squares

        attacked_squares = self.board.get_pieces_attacked_by("h2")
        assert len(attacked_squares) == 0
        self.board.move("g2", "g3")
        attacked_squares = self.board.get_pieces_attacked_by("h2")
        assert len(attacked_squares) == 0
        
        self.board.move("g7", "g3")
        attacked_squares = self.board.get_pieces_attacked_by("h2")
        assert len(attacked_squares) == 1
        attacked_squares = self.board.get_pieces_attacked_by("g3")
        assert len(attacked_squares) == 2

    def test_get_player_from_square(self):
        try:
            self.board.get_player_from_square("a3")
        except Exception as e:
            assert "square a3 is empty" == f"{e}"
        try:
            self.board.get_player_from_square("a4")
        except Exception as e:
            assert "square a4 is empty" == f"{e}"
        assert self.board.LIGHT_PLAYER == self.board.get_player_from_square("a1")
        assert self.board.DARK_PLAYER == self.board.get_player_from_square("a8")

    def test_move(self):
        from_square = "a2"
        to_square = "a4"
        assert "P" == self.board.get_piece(from_square)
        assert None == self.board.get_piece(to_square)
        self.board.move(from_square, to_square)
        assert None == self.board.get_piece(from_square)
        assert "P" == self.board.get_piece(to_square)

    def test_get_bishop_legal_moves(self):
        legal_moves = self.board.get_bishop_legal_moves("c1")
        assert len(legal_moves) == 0
        self.board.move("b2", "b3")
        legal_moves = self.board.get_bishop_legal_moves("c1")
        assert len(legal_moves) == 2
        self.board.move("d2", "d3")
        legal_moves = self.board.get_bishop_legal_moves("c1")
        assert len(legal_moves) == 7
        self.board.move("b3", "b2")
        legal_moves = self.board.get_bishop_legal_moves("c1")
        assert len(legal_moves) == 5
        self.board.move("c1", "b2")
        legal_moves = self.board.get_bishop_legal_moves("b2")
        assert len(legal_moves) == 7
        self.board.move("f7", "f6")
        legal_moves = self.board.get_bishop_legal_moves("b2")
        assert len(legal_moves) == 6
        self.board.move("e7", "e5")
        legal_moves = self.board.get_bishop_legal_moves("b2")
        assert len(legal_moves) == 5
        self.board.move("e5", "e4")
        legal_moves = self.board.get_bishop_legal_moves("b2")
        assert len(legal_moves) == 6

    def test_out_of_bounds(self):
        assert False == self.board.is_on_board("d0")

    def test_get_squares_ahead(self):
        # Initial Queen's bishop position
        squares_ahead = self.board.get_squares_ahead("c1", -1, 1)
        assert len(squares_ahead) == 0
        squares_ahead = self.board.get_squares_ahead("c1", 1, 1)
        assert len(squares_ahead) == 0
        squares_ahead = self.board.get_squares_ahead("c1", 1, -1)
        assert len(squares_ahead) == 0
        squares_ahead = self.board.get_squares_ahead("c1", -1, -1)
        assert len(squares_ahead) == 0
        # Only white player moves here
        # b3 then bishop b2
        self.board.move("b2", "b3")
        self.board.move("c1", "b2")
        squares_ahead = self.board.get_squares_ahead("b2", -1, 1)
        assert len(squares_ahead) == 1
        squares_ahead = self.board.get_squares_ahead("b2", 1, 1)
        assert len(squares_ahead) == 5
        squares_ahead = self.board.get_squares_ahead("b2", 1, -1)
        assert len(squares_ahead) == 1
        squares_ahead = self.board.get_squares_ahead("b2", -1, -1)
        assert len(squares_ahead) == 0
        # c3
        self.board.move("c2", "c3")
        squares_ahead = self.board.get_squares_ahead("b2", -1, 1)
        assert len(squares_ahead) == 1
        squares_ahead = self.board.get_squares_ahead("b2", 1, 1)
        assert len(squares_ahead) == 0
        squares_ahead = self.board.get_squares_ahead("b2", 1, -1)
        assert len(squares_ahead) == 1
        squares_ahead = self.board.get_squares_ahead("b2", -1, -1)
        assert len(squares_ahead) == 0

    def test_get_knight_moves(self):
        moves = self.board.get_knight_moves("b1", 1, 2)
        assert len(moves) == 2
        moves = self.board.get_knight_moves("b1", 2, 1)
        assert len(moves) == 1

    def test_get_knight_legal_moves(self):
        legal_moves = self.board.get_knight_legal_moves("b1")
        assert len(legal_moves) == 2
        self.board.move("b1", "c3")
        legal_moves = self.board.get_knight_legal_moves("c3")
        assert len(legal_moves) == 5
        self.board.move("c3", "d5")
        legal_moves = self.board.get_knight_legal_moves("d5")
        assert len(legal_moves) == 8
        # reset knight position
        self.board.move("d5", "b1")
        # c3 then a3 to block the knight's path
        self.board.move("c2", "c3")
        legal_moves = self.board.get_knight_legal_moves("b1")
        assert len(legal_moves) == 1
        self.board.move("a2", "a3")
        legal_moves = self.board.get_knight_legal_moves("b1")
        assert len(legal_moves) == 0
        # board edge test
        self.board.move("b2", "b6")
        legal_moves = self.board.get_knight_legal_moves("b6")
        assert len(legal_moves) == 6
    
    def test_get_rook_legal_moves(self):
        legal_moves = self.board.get_rook_legal_moves("a1")
        assert len(legal_moves) == 0
        self.board.move("a2", "a3")
        legal_moves = self.board.get_rook_legal_moves("a1")
        assert len(legal_moves) == 1
        self.board.move("a3", "a4")
        legal_moves = self.board.get_rook_legal_moves("a1")
        assert len(legal_moves) == 2
        self.board.move("a1", "a3")
        legal_moves = self.board.get_rook_legal_moves("a3")
        assert len(legal_moves) == 9
        self.board.move("a3", "b3")
        legal_moves = self.board.get_rook_legal_moves("b3")
        assert len(legal_moves) == 11
        self.board = chessboard.ChessBoard(100, "8/1r6/8/8/8/8/8/8" + self.board.get_default_fen_end())
        legal_moves = self.board.get_rook_legal_moves("b7")
        assert "b8" in legal_moves

    def test_get_queen_legal_moves(self):
        legal_moves = self.board.get_queen_legal_moves("d1")
        assert len(legal_moves) == 0
        self.board.move("d1", "d3")
        legal_moves = self.board.get_queen_legal_moves("d3")
        assert len(legal_moves) == 18
        self.board.move("d3", "d2")
        legal_moves = self.board.get_queen_legal_moves("d2")
        assert len(legal_moves) == 13

    def test_get_king_legal_moves(self):
        legal_moves = self.board.get_king_legal_moves("e1")
        assert len(legal_moves) == 0
        self.board.move("e2", "e4")
        legal_moves = self.board.get_king_legal_moves("e1")
        assert len(legal_moves) == 1
        self.board.move("e1", "e2")
        legal_moves = self.board.get_king_legal_moves("e2")
        assert len(legal_moves) == 4
        # Reset the board
        self.board = chessboard.ChessBoard(100)
        self.board.move("f2", "f3")
        legal_moves = self.board.get_king_legal_moves("e1")
        assert len(legal_moves) == 1
        # Put dark bishop on a checking square
        self.board.move("f8", "h4")
        legal_moves = self.board.get_king_legal_moves("e1")
        assert len(legal_moves) == 0
        # Reinitialize the board with new config
        fen = "8/8/8/8/8/8/8/8" + self.board.get_default_fen_end()
        self.board = chessboard.ChessBoard(100, fen)
        self.board.configuration["c2"] = "K"
        self.board.configuration["c3"] = "q"
        legal_moves = self.board.get_king_legal_moves("c2")
        assert self.board.configuration["c3"] == "q"

    def test_is_in_check(self):
        assert False == self.board.is_in_check("e1")
        self.board.move("d2", "d3")
        self.board.move("f2", "f3")
        self.board.move("f8", "b4")
        assert True == self.board.is_in_check("e1")
        self.board.move("e1", "f2")
        assert False == self.board.is_in_check("f2")

    def test_knight_cannot_expose_king_to_check(self):
        fen = "4r1k1/8/8/8/8/8/4N3/4K3 w - - 0 1"
        self.board = chessboard.ChessBoard(100, fen)

        legal_moves = self.board.get_legal_moves("N", "e2")

        assert len(legal_moves) == 0

    def test_non_king_can_block_check(self):
        fen = "4r1k1/8/8/8/8/2B5/8/4K3 w - - 0 1"
        self.board = chessboard.ChessBoard(100, fen)
        assert self.board.is_in_check("e1")

        legal_moves = self.board.get_legal_moves("B", "c3")
        assert "e5" in legal_moves
        self.board.move("c3", "e5")

        assert not self.board.is_in_check("e1")

    def test_non_king_can_capture_checking_piece(self):
        fen = "4r1k1/8/8/8/8/8/3R4/4K3 w - - 0 1"
        self.board = chessboard.ChessBoard(100, fen)
        assert self.board.is_in_check("e1")

        legal_moves = self.board.get_legal_moves("R", "d2")
        assert "e8" in legal_moves
        self.board.move("d2", "e8")

        assert not self.board.is_in_check("e1")

    def test_pawn_attacks_empty_diagonal_square(self):
        fen = "7k/8/8/8/3P4/8/8/7K w - - 0 1"
        self.board = chessboard.ChessBoard(100, fen)

        assert self.board.get_piece("e5") is None
        assert self.board.is_square_attacked_by_player("e5", self.board.LIGHT_PLAYER)
        assert "e5" not in self.board.get_legal_moves("P", "d4")

    def test_pawn_attack_counts_as_check_on_king(self):
        fen = "7k/8/8/4p3/5K2/8/8/8 w - - 0 1"
        self.board = chessboard.ChessBoard(100, fen)

        assert self.board.is_in_check("f4")

    def test_castling_is_forbidden_through_attacked_squares(self):
        positions = [
            "5r1k/8/8/8/8/8/8/4K2R w K - 0 1",  # f1 is attacked
            "6rk/8/8/8/8/8/8/4K2R w K - 0 1",  # g1 is attacked
        ]
        for fen in positions:
            with self.subTest(fen=fen):
                self.board = chessboard.ChessBoard(100, fen)
                legal_moves = self.board.get_legal_moves("K", "e1")
                assert "g1" not in legal_moves

    def test_black_short_castling_is_legal(self):
        fen = "r3k2r/8/8/8/8/8/8/4K3 b kq - 0 1"
        self.board = chessboard.ChessBoard(100, fen)
        self.board.current_player = self.board.DARK_PLAYER

        legal_moves = self.board.get_legal_moves("k", "e8")

        assert "g8" in legal_moves

    def test_short_castling_moves_rook(self):
        fen = "4k3/8/8/8/8/8/8/4K2R w K - 0 1"
        self.board = chessboard.ChessBoard(100, fen)
        assert "g1" in self.board.get_legal_moves("K", "e1")

        self.board.move("e1", "g1")

        assert self.board.get_piece("g1") == "K"
        assert self.board.get_piece("f1") == "R"
        assert self.board.get_piece("h1") is None

    def test_is_checkmate(self):
        self.board = chessboard.ChessBoard(100)
        assert False == self.board.is_checkmate("e1")
        self.board.move("d2", "d3")
        self.board.move("f8", "b4")
        assert True == self.board.is_checkmate("e1")
        self.board.move("f2", "f3")
        assert False == self.board.is_checkmate("e1")

    def test_get_short_castle_move(self):
        self.board.configuration["f1"] = None
        self.board.configuration["g1"] = None
        legal_moves = self.board.get_short_castle_move("e1")
        assert len(legal_moves) == 1
        assert "g1" in legal_moves
        # Queen b6
        self.board.move("d8", "b6")
        legal_moves = self.board.get_short_castle_move("e1")
        assert len(legal_moves) == 1
        assert "g1" in legal_moves
        # f3
        self.board.move("f2", "f3")
        legal_moves = self.board.get_short_castle_move("e1")
        # Not possible to castle through a check
        assert len(legal_moves) == 0
        self.board.move("e2", "e3")
        legal_moves = self.board.get_short_castle_move("e1")
        assert len(legal_moves) == 1
        assert "g1" in legal_moves
        self.board.move("h1", "g1")
        legal_moves = self.board.get_short_castle_move("e1")
        assert len(legal_moves) == 0
        self.board.move("g1", "h1")
        legal_moves = self.board.get_short_castle_move("e1")
        assert len(legal_moves) == 0
        assert "g1" not in legal_moves
    
    def test_long_castle(self):
        self.board.configuration["b1"] = None
        self.board.configuration["c1"] = None
        self.board.configuration["d1"] = None
        legal_moves = self.board.get_long_castle_move("e1")
        assert len(legal_moves) == 1
        assert "c1" in legal_moves
    
    def test_switch_player(self):
        assert self.board.LIGHT_PLAYER == self.board.current_player
        self.board.switch_player()
        assert self.board.DARK_PLAYER == self.board.current_player
        self.board.switch_player()
        assert self.board.LIGHT_PLAYER == self.board.current_player

    def test_is_stalemate(self):
        # Stalemate: White King in a8 and black Queen in c6
        self.board = chessboard.ChessBoard(100, "K7/1r6/2q5/8/8/8/8/8" + self.board.get_default_fen_end())
        assert self.board.is_stalemated(self.board.LIGHT_PLAYER)
        # Not stalemate: Same config but a white pawn is in a2
        self.board = chessboard.ChessBoard(100, "K7/1r6/2q5/8/8/8/P7/8" + self.board.get_default_fen_end())
        assert not self.board.is_stalemated(self.board.LIGHT_PLAYER)
    
    def test_is_checkmate2(self):
        # Checkmate: White king is in check and has no safe space to go, and no piece can capture the attacker while not still being in check
        self.board = chessboard.ChessBoard(100, "K7/1r6/2q5/8/8/8/P7/8" + self.board.get_default_fen_end())
        assert not self.board.is_checkmate("a8")
        self.board.move("a2", "a4")
        self.board.move("c6", "c8")
        # white king should be checkmated
        assert self.board.is_checkmate("a8")

    def test_to_fen(self):
        fen = self.board.to_fen()
        assert fen == "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
    
    def test_is_next_file(self):
        assert self.board.is_next_file(0, 0) == False
        assert self.board.is_next_file(0, 1) == True
        assert self.board.is_next_file(1, 0) == True
        assert self.board.is_next_file(2, 0) == False
        assert self.board.is_next_file(0, 2) == False

    def test_get_en_passant_move(self):
        fen = "8/pppppppp/8/P7/8/8/8/8 w KQkq - 0 1"
        self.board = chessboard.ChessBoard(100, fen)
        a5_move = self.board.get_en_passant_move("a5")
        assert len(a5_move) == 0
        legal_moves = self.board.get_legal_moves(self.board.PAWN, "a5")
        assert len(legal_moves) == 1
        self.board.move("b7", "b5")
        a5_move = self.board.get_en_passant_move("a5")
        assert len(a5_move) == 1
        assert "b6" in a5_move
        legal_moves = self.board.get_legal_moves(self.board.PAWN, "a5")
        assert len(legal_moves) == 2
        assert "b6" in legal_moves
        assert "a6" in legal_moves
    
    def test_take_en_passant_for_white_on_B_file_from_A_file(self):
        fen = "8/pppppppp/8/P7/8/8/8/8 w KQkq - 0 1"
        self.board = chessboard.ChessBoard(100, fen)
        self.board.move("b7", "b5")
        assert self.board.get_piece("b7") is None
        assert self.board.get_piece("b5") is not None
        self.board.move("a5", "b6")
        # test that taking en passant works
        assert self.board.get_piece("b5") is None

    def test_take_en_passant_for_white_on_A_file_from_B_file(self):
        fen = "8/pppppppp/8/1P6/8/8/8/8 w KQkq - 0 1"
        self.board = chessboard.ChessBoard(100, fen)
        self.board.move("a7", "a5")
        assert self.board.get_piece("a7") is None
        assert self.board.get_piece("a5") is not None
        self.board.move("b5", "a6")
        assert self.board.get_piece("a5") is None
    
    def test_take_en_passant_for_black_on_A_file_from_B_file(self):
        fen = "8/8/8/8/1p6/8/PPPPPPPP/8 w KQkq - 0 1"
        self.board = chessboard.ChessBoard(100, fen)
        self.board.move("a2", "a4")
        assert self.board.get_piece("a2") is None
        assert self.board.get_piece("a4") is not None
        legal_moves = self.board.get_legal_moves(self.board.PAWN, "b4")
        assert "a3" in legal_moves
        self.board.move("b4", "a3")
        assert self.board.get_piece("a4") is None

    def test_take_en_passant_for_black_on_B_file_from_A_file(self):
        fen = "8/8/8/8/p7/8/PPPPPPPP/8 w KQkq - 0 1"
        self.board = chessboard.ChessBoard(100, fen)
        self.board.move("b2", "b4")
        assert self.board.get_piece("b2") is None
        assert self.board.get_piece("b4") is not None
        self.board.move("a4", "b3")
        assert self.board.get_piece("a3") is None

    def test_take_en_passant_for_white_on_B_file_from_A_file_2(self):
        fen = "rnbqkb1r/pppppppp/7n/2P5/8/8/PP1PPPPP/RNBQKBNR w KQkq - 0 1"
    # rnbqkb1r/p1pppppp/7n/1pP5/8/8/PP1PPPPP/RNBQKBNR w KQkq - 0 1
    # rnbqkb1r/p1pppppp/1P5n/1p6/8/8/PP1PPPPP/RNBQKBNR w KQkq - 0 1
        self.board = chessboard.ChessBoard(100, fen)
        self.board.move("b7", "b5")
        assert self.board.get_piece("b7") is None
        assert self.board.get_piece("b5") is not None
        self.board.move("c5", "b6")
        assert self.board.get_piece("b5") is None

    def test_moves_is_empty_on_game_start(self):
        self.board = chessboard.ChessBoard(100)
        assert len(self.board.moves) == 0
    
    def test_moves_length_is_one_after_first_move(self):
        self.board = chessboard.ChessBoard(100)
        self.board.move("e2", "e4")
        assert len(self.board.moves) == 1
        assert self.board.moves[0].color == self.board.LIGHT_PLAYER
        assert self.board.moves[0].piece == "P"
        assert self.board.moves[0].origin == "e2"
        assert self.board.moves[0].destination == "e4"

    def test_moves_length_is_two_after_second_move(self):
        self.board = chessboard.ChessBoard(100)
        self.board.move("e2", "e4")
        self.board.move("e7", "e5")
        assert len(self.board.moves) == 2
        assert self.board.moves[1].color == self.board.DARK_PLAYER
        assert self.board.moves[1].piece == "P"
        assert self.board.moves[1].origin == "e7"
        assert self.board.moves[1].destination == "e5"

    def test_pawn_promotion_white(self):
        # White pawn moves to the 8th rank and should be promoted to a Queen by default
        fen = "8/6P1/8/8/8/8/8/8 w KQkq - 0 1"
        self.board = chessboard.ChessBoard(100, fen)
        # move white pawn from g7 to g8
        self.board.move("g7", "g8")
        assert self.board.get_piece("g8") == "Q"

    def test_pawn_promotion_black(self):
        # Black pawn moves to the 1st rank and should be promoted to a queen by default
        # place a black pawn on a2 (second rank from bottom)
        fen = "8/8/8/8/8/8/p7/8 w KQkq - 0 1"
        self.board = chessboard.ChessBoard(100, fen)
        # Set current player to black so the pawn can move
        self.board.current_player = self.board.DARK_PLAYER
        self.board.move("a2", "a1")
        assert self.board.get_piece("a1") == "q"

    def test_pin_prevents_illegal_moves(self):
        # Black rook on e8 pins white rook on e2 to the white king on e1
        fen = "4r3/8/8/8/8/8/4R3/4K3 w - - 0 1"
        self.board = chessboard.ChessBoard(100, fen)
        legal_moves = self.board.get_legal_moves(self.board.ROOK, "e2")
        # The rook is pinned: it should only be allowed to move along the e-file (to continue blocking)
        assert all(mv.startswith('e') for mv in legal_moves)

    def test_threefold_repetition_detected(self):
        # Create a simple position with a sequence that repeats 3 times
        # Start with white moving b2-b3, black moves b7-b6, white moves b3-b2, black moves b6-b7
        # This sequence repeats 3 times in total
        self.board = chessboard.ChessBoard(100)
        # Move 1: Wh b2-b3
        self.board.move("b2", "b3")
        self.board.switch_player()
        # Move 2: Bk b7-b6
        self.board.move("b7", "b6")
        self.board.switch_player()
        # Move 3: Wh b3-b2 (back to starting)
        self.board.move("b3", "b2")
        self.board.switch_player()
        # Move 4: Bk b6-b7 (back to starting)
        self.board.move("b6", "b7")
        self.board.switch_player()
        # Now we have seen this position 2 times, репeat once more:
        # Move 5: Wh b2-b3
        self.board.move("b2", "b3")
        self.board.switch_player()
        # Move 6: Bk b7-b6
        self.board.move("b7", "b6")
        self.board.switch_player()
        # Move 7: Wh b3-b2
        self.board.move("b3", "b2")
        self.board.switch_player()
        # Move 8: Bk b6-b7
        self.board.move("b6", "b7")
        self.board.switch_player()
        # Now we have seen this position 3 times
        assert self.board.is_threefold_repetition()

    def test_fifty_move_rule_detected(self):
        # Simple test: set counter to 99 and make one more non-pawn, non-capture move
        fen = "rnbqkb1r/pppppppp/5n2/8/8/5N2/PPPPPPPP/RNBQKB1R w KQkq - 0 1"
        self.board = chessboard.ChessBoard(100, fen)
        # Manually set the fifty-move counter to 99 half-moves
        self.board.fifty_move_counter = 99
        # Make a knight move (non-pawn, non-capture) to increment counter to 100
        self.board.move("f3", "h4")  # White knight from f3 to h4, no capture
        assert self.board.is_fifty_move_draw()

    def test_insufficient_material_king_vs_king(self):
        # King vs King is insufficient material for checkmate
        fen = "4k3/8/8/8/8/8/8/4K3 w - - 0 1"
        self.board = chessboard.ChessBoard(100, fen)
        assert self.board.is_insufficient_material()

    def test_insufficient_material_king_knight_vs_king(self):
        # King and Knight vs King is insufficient material
        fen = "4k3/8/8/8/8/8/8/4KN2 w - - 0 1"
        self.board = chessboard.ChessBoard(100, fen)
        assert self.board.is_insufficient_material()

    def test_insufficient_material_king_bishop_vs_king(self):
        # King and Bishop vs King is insufficient material
        fen = "4k3/8/8/8/8/8/8/4KB2 w - - 0 1"
        self.board = chessboard.ChessBoard(100, fen)
        assert self.board.is_insufficient_material()

    def test_sufficient_material_with_pawns(self):
        # King and Pawn is sufficient material (can promote)
        fen = "4k3/8/8/8/8/8/P7/4K3 w - - 0 1"
        self.board = chessboard.ChessBoard(100, fen)
        assert not self.board.is_insufficient_material()

    def test_sufficient_material_with_rooks(self):
        # Rooks are sufficient material for checkmate
        fen = "4k3/8/8/8/8/8/8/4KR2 w - - 0 1"
        self.board = chessboard.ChessBoard(100, fen)
        assert not self.board.is_insufficient_material()

    def test_bug_en_passant_move_available(self):
        # Bug 1: When in position of en passant, no en passant move is allowed
        # Create a position where black pawn moves 2 squares and white pawn can capture en passant
        fen = "8/pppppppp/8/P7/8/8/8/8 w KQkq - 0 1"
        self.board = chessboard.ChessBoard(100, fen)
        # Black pawn moves 2 squares from b7 to b5
        self.board.move("b7", "b5")
        self.board.switch_player()
        # White pawn should be able to capture en passant from a5 to b6
        legal_moves = self.board.get_legal_moves(self.board.PAWN, "a5")
        assert "b6" in legal_moves, f"En passant capture not available. Legal moves: {legal_moves}"

    def test_bug_pawn_at_row_6_white(self):
        # Bug 2: When pawn moves to row 6 for white or row 3 for black, it disappears
        # White pawn should not disappear when moving to row 6
        fen = "8/8/8/8/8/8/1P6/8 w KQkq - 0 1"
        self.board = chessboard.ChessBoard(100, fen)
        self.board.move("b2", "b6")  # Move pawn to row 6
        assert self.board.get_piece("b6") == "P", "White pawn disappeared at row 6!"

    def test_bug_pawn_at_row_3_black(self):
        # Bug 2: When pawn moves to row 6 for white or row 3 for black, it disappears
        # Black pawn should not disappear when moving to row 3
        fen = "8/1p6/8/8/8/8/8/8 b KQkq - 0 1"
        self.board = chessboard.ChessBoard(100, fen)
        self.board.current_player = self.board.DARK_PLAYER
        self.board.move("b7", "b3")  # Move pawn to row 3
        assert self.board.get_piece("b3") == "p", "Black pawn disappeared at row 3!"

    if __name__ == "__main__":
        pass
